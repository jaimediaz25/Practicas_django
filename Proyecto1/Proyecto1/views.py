from django.http import HttpResponse
def saludo(request):
    return HttpResponse("MI PRIMER PAGINA CON DJANGO: JAIME DIAZ GONZALEZ")
def despedida(request):
    return HttpResponse("ADIOS JAIME DIAZ")