"""Read-only replay of documentary raw-case identity, summary and failed-test-name checks."""
import argparse, csv, hashlib, io, json, pathlib, re, zipfile

def sha(data):
    return hashlib.sha256(data).hexdigest()

def run(ledger, archives):
    ledger = pathlib.Path(ledger)
    raw = ledger.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == '0797476087077b1487a2f03bf13a0ccee25396f7'
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    assert len(rows) == 31
    bundles, idx = [], {}
    for path in sorted(map(pathlib.Path, archives)):
        with zipfile.ZipFile(path) as outer:
            assert outer.testzip() is None
            bundles.append({'archive':path.name,'sha256':sha(path.read_bytes()),'entries':len(outer.namelist())})
            for name in outer.namelist():
                if name.endswith('.zip'):
                    idx.setdefault(pathlib.PurePosixPath(name).name, []).append((path,name))
    output = []
    for row in rows:
        hits = []
        for path, name in idx.get(row['archived_result_zip_basename'], []):
            with zipfile.ZipFile(path) as outer:
                nested = outer.read(name)
            with zipfile.ZipFile(io.BytesIO(nested)) as z:
                result = json.loads(z.read('result.json'))
                if result['run_id'] != row['run_id']:
                    continue
                assert z.testzip() is None
                meta = json.loads(z.read('metadata.json'))
                abs_row = json.loads(z.read('abs_instance.json'))
                abs_row = abs_row[0] if isinstance(abs_row, list) else abs_row
                pred = json.loads(z.read('one_prediction.jsonl'))
                assert meta['instance_id'] == abs_row['instance_id'] == pred['instance_id'] == row['instance_id']
                assert str(meta['sample']) == row['sample']
                assert sha(pred['model_patch'].encode()) == meta['patch_sha256'] == row['patch_sha256']
                assert sha(abs_row['test_patch'].encode()) == meta['test_patch_sha256'] == row['test_patch_sha256']
                assert abs_row['base_commit'] == meta['base_commit'] == result['base_commit']
                assert meta['dataset_revision'] == 'b5515d1dce40036633293b70477f0633b24593f7'
                assert meta['test_dataset_revision'] == '79fc07a8f4ce5e3720e069948073f5f910b7577b'
                lognames = [n for n in z.namelist() if n.endswith('/test_output.txt')]
                assert len(lognames) == 1
                logbytes = z.read(lognames[0]); log = logbytes.decode('utf-8', errors='replace')
                assert row['raw_test_summary'].strip(' =\t\r\n') in log
                methods = [m.split('::')[-1].split(':')[-1].strip() for m in row['observed_failed_subtests'].split(' | ')]
                for method in methods:
                    pat = r'(?m)^(?:FAIL: |ERROR: |FAILED\s+\S*::)' + re.escape(method) + r'\b|^' + re.escape(method) + r' [EF](?:\s|$)'
                    assert re.search(pat, log), (row['run_id'],method)
                hits.append({'archive':path.name,'nested_sha256':sha(nested),'log_sha256':sha(logbytes),'problem_sha256':sha(abs_row['problem_statement'].encode()),'collector_outcome':result['outcome'],'failed_identifiers':len(methods),'patch_diff_check':result.get('patch_diff_check'),'base_check':result.get('base_commit_check'),'test_application_check':result.get('augmented_test_patch_check')})
        assert hits and len({h['nested_sha256'] for h in hits}) == 1
        output.append({'sample':int(row['sample']),'offset':int(row['offset']),'instance_id':row['instance_id'],'run_id':row['run_id'],'copies':len(hits),**hits[0]})
    return {'bundles':bundles,'rows':output,'case_count':len(output),'failure_identifiers':sum(r['failed_identifiers'] for r in output),'duplicate_cases':sum(r['copies']>1 for r in output),'limits':'Identity and logged failure evidence only; no fresh execution or semantic adjudication.'}

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('ledger'); p.add_argument('output'); p.add_argument('archives', nargs='+'); a = p.parse_args()
    result = run(a.ledger,a.archives)
    pathlib.Path(a.output).write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print('cases',result['case_count'],'reported failure identifiers',result['failure_identifiers'],'duplicate cases',result['duplicate_cases'])
