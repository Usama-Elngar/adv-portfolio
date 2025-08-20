from django.db import models

# Create your models here.

# 🟢 نموذج المشاريع
class Project(models.Model):
    title = models.CharField(max_length=200)  # عنوان المشروع
    description = models.TextField()          # وصف المشروع
    link = models.URLField(blank=True, null=True)  # رابط خارجي (اختياري)
    created_at = models.DateTimeField(auto_now_add=True)  # تاريخ الإضافة

    def __str__(self):
        return self.title


# 🟢 نموذج المهارات
class Skill(models.Model):
    name = models.CharField(max_length=100)   # اسم المهارة
    level = models.CharField(max_length=50, blank=True, null=True)  # مستوى المهارة (اختياري)

    def __str__(self):
        return self.name


# 🟢 نموذج الرسائل/التواصل
class Contact(models.Model):
    name = models.CharField(max_length=100)   # اسم المرسل
    email = models.EmailField()               # الإيميل
    message = models.TextField()              # محتوى الرسالة
    sent_at = models.DateTimeField(auto_now_add=True)  # تاريخ الإرسال

    def __str__(self):
        return f"رسالة من {self.name}"
