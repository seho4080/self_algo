from django.contrib import admin
from .models import Artist, Song

# Register your models here.
# 문제 03. 관리자 페이지 모델 등록 (10점)
admin.site.register([Artist,Song])

