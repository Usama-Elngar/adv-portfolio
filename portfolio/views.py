from django.shortcuts import render
from .models import Project, Skill

# Create your views here.
# الصفحة الرئيسية المؤقتة
# ملاحظة: سنستبدل هذا لاحقًا بواجهة Tailwind احترافية

def home(request):
    projects = Project.objects.all()[:3]  # آخر 3 مشاريع بس
    skills = Skill.objects.all()
    return render(request, "portfolio/home.html", {"projects": projects, "skills": skills})

def projects(request):
    projects = Project.objects.all()
    return render(request, "portfolio/projects.html", {"projects": projects})

def skills(request):
    skills = Skill.objects.all()
    return render(request, "portfolio/skills.html", {"skills": skills})

def contact(request):
    return render(request, "portfolio/contact.html")
