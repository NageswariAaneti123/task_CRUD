from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from app.serializers import *
class TaskCRUD(APIView):
    def get(self,request,pk=None):
        if pk==None:
            QSLPO=Task.objects.all()
            MJPO=TaskMS(QSLPO,many=True)
            return Response(MJPO.data)
        else:
            QSLPO=Task.objects.get(pk=pk)
            JPO=TaskMS(QSLPO)
            return Response(JPO.data)
    def post(self,request,pk=None):
        JsonPO=request.data
        OrmPO=TaskMS(data=JsonPO)
        if OrmPO.is_valid():
            OrmPO.save()
            return Response({'Success':'Product is Created'})
        else:
            return Response({'failure':'Invalid'})
        
    def put(self,request,pk=None):
        JsonPO=request.data
        PO=Task.objects.get(pk=pk)
        OrmPO=TaskMS(PO,data=JsonPO)
        if OrmPO.is_valid():
            OrmPO.save()
            return Response({'Success':'Product is Update'})
        else:
            return Response({'failure':'Invalid'})
    def patch(self,request,pk=None):
        JsonPO=request.data
        PO=Task.objects.get(pk=pk)
        OrmPO=TaskMS(PO,data=JsonPO,partial=True)
        if OrmPO.is_valid():
            OrmPO.save()
            return Response({'Success':'Product is Update'})
        else:
            return Response({'failure':'Invalid'})
        
    def delete(self,request,pk=None):
        PO=Task.objects.get(pk=pk)
        PO.delete()
        return Response({'delete':'Product is delete'})
      
    

