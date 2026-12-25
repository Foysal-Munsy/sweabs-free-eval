# Upstream-only behaviour check for lookup_allowed (django PR 16661). No agent patch involved.
import sys; sys.path.insert(0, sys.argv[1])
import django; from django.conf import settings
settings.configure(INSTALLED_APPS=['django.contrib.contenttypes','django.contrib.auth','django.contrib.admin','django.contrib.messages','django.contrib.sessions'],DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':':memory:'}},DEFAULT_AUTO_FIELD='django.db.models.AutoField')
django.setup()
from django.db import models
from django.contrib.admin import ModelAdmin, AdminSite
class Country(models.Model):
    name=models.CharField(max_length=9)
    class Meta: app_label='x'
class Place(models.Model):
    country=models.ForeignKey(Country,models.CASCADE)
    class Meta: app_label='x'
class Restaurant(models.Model):
    place=models.OneToOneField(Place,models.CASCADE,primary_key=True)
    class Meta: app_label='x'
class Waiter(models.Model):
    restaurant=models.ForeignKey(Restaurant,models.CASCADE)
    class Meta: app_label='x'
for lf in (['restaurant__place__country'],['restaurant__place__country__name'],['restaurant__place__country','restaurant__place__country__name'],[]):
    A=type('A',(ModelAdmin,),{'list_filter':lf}); ma=A(Waiter,AdminSite())
    print(lf,{l:(ma.lookup_allowed(l,'1',None) if ma.lookup_allowed.__code__.co_argcount>3 else ma.lookup_allowed(l,'1')) for l in ('restaurant__place','restaurant__place__country','restaurant__place__country__name')})
