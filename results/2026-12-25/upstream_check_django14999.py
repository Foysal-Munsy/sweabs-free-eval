# Unmodified upstream: RenameModel, unchanged explicit db_table, model is the M2M target. No agent patch involved.
import sys; sys.path.insert(0, sys.argv[1])
import django; from django.conf import settings
settings.configure(INSTALLED_APPS=[],DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':':memory:'}},DEFAULT_AUTO_FIELD='django.db.models.AutoField')
django.setup()
from django.db import connection, migrations, models
from django.db.migrations.state import ProjectState
from django.test.utils import CaptureQueriesContext
for kind in ('fk','m2m'):
    a='ap'+kind; st=ProjectState()
    f=models.ForeignKey(a+'.Target',models.CASCADE) if kind=='fk' else models.ManyToManyField(a+'.Target')
    ops=[migrations.CreateModel('Target',[('id',models.AutoField(primary_key=True))],options={'db_table':a+'_t'}),
         migrations.CreateModel('Other',[('id',models.AutoField(primary_key=True)),('rel',f)])]
    for op in ops:
        n=st.clone(); op.state_forwards(a,n)
        with connection.schema_editor() as e: op.database_forwards(a,e,st,n)
        st=n
    op=migrations.RenameModel('Target','TargetRenamed'); n=st.clone(); op.state_forwards(a,n)
    with CaptureQueriesContext(connection) as q:
        with connection.schema_editor() as e: op.database_forwards(a,e,st,n)
    ddl=[x['sql'] for x in q if not x['sql'].startswith(('PRAGMA','BEGIN','SAVEPOINT','RELEASE'))]
    T=n.apps.get_model(a,'TargetRenamed'); O=n.apps.get_model(a,'Other')
    try:
        t=T.objects.create()
        if kind=='fk': O.objects.create(rel=t)
        else: O.objects.create().rel.add(t)
        r='ORM write OK'
    except Exception as ex: r='ORM write FAILS: %s: %s'%(type(ex).__name__,ex)
    print('  ',kind,'schema statements:',len(ddl),'|',r)
