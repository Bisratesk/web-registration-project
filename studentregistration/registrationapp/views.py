from django.shortcuts import render,redirect
from .models import Student,Department

# Create your views here.
def home(request):
    return render(request,'home.html')
def registration(request):
    registratedstudents=Student.objects.filter(studvisibility=True)
    return render(request,'registration.html',{'regstudents':registratedstudents})
def about(request):
    return render(request,'detailedinfo.html')
def addstudents(request):
    if request.method=='POST':
        studentname=request.POST.get('studentname')
        studentyear=request.POST.get('studentyear')
        studentpicture=request.FILES.get('studentpicture')
        studentdep=request.POST.get('studentdepartment')

        studentdepartment=Department.objects.get(id=studentdep)

        Student.objects.create(
            studentname=studentname,
            studentyear=studentyear,
            studentpicture=studentpicture,
            studentdepartment=studentdepartment
        )

        return redirect('registration_url')
    student=Student.objects.all()
    studentdep=Department.objects.all()

    return render(request,'addstudents.html',{'allstudent':student , 'studentdepartment':studentdep})

        
def deletestudents(request,id):
    stud=Student.objects.get(id=id)
    stud.studvisibility=False
    stud.save()
    return redirect('registration_url')
def editstudents(request,id):
    stud=Student.objects.get(id=id)
    department=Department.objects.all()
    if request.method =='POST':
        stud.studentname=request.POST.get('studentname')
        stud.studentyear=request.POST.get('studentyear')
        stud.studentpicture=request.FILES.get('studentpicture')
        studentdepartment_id=request.POST.get('studentdepartment')
        stud.studentdepartment=Department.objects.get(id=studentdepartment_id)

        stud.save()
        return redirect('registration_url')
    return render ( request,'editstudents.html',{'stud':stud,'department':department})

