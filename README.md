Microproyecto 2 - Computación en la Nube (AKS)
👨‍🎓 Información del Estudiante

Universidad: Universidad Autónoma de Occidente
Asignatura: Computación en la Nube
Proyecto: Microproyecto 2
Estudiante: Alejandro Bolanos

🎯 Resumen
Este repositorio contiene los artefactos del Microproyecto 2:

Creación de un clúster AKS (MiClusterAKS) en Azure.
Despliegue de una aplicación clasificadora (versión stub ligera).
Despliegue de una app alternativa (nginx) para demostrar funcionamiento.
Evidencias de monitoreo (Azure Monitor / AKS Insights) y comandos usados.

🏗️ Estructura

app_stub.py, Dockerfile, deployment.yaml, service.yaml: app clasificador (stub).
deployment-hello.yaml, service-hello.yaml: demo nginx.
evidencia/: salidas de comandos y capturas de pantalla usadas en la sustentación.

📋 Cómo desplegar (resumen de pasos)

Obtener credenciales AKS:

bashaz aks get-credentials --resource-group RG_Kubernetes_MP --name MiClusterAKS

Desplegar la app stub:

bashkubectl apply -f deployment.yaml
kubectl apply -f service.yaml

Verificar pods/servicios:

bashkubectl get pods -l app=image-classifier
kubectl get svc image-classifier-service

Probar:

bashwget https://raw.githubusercontent.com/pytorch/hub/master/images/dog.jpg -O dog.jpg
curl -X POST -F img=@dog.jpg http://&lt;EXTERNAL-IP&gt;/predict
🔧 Comandos clave (evidencias)
Se generaron archivos con las salidas de:

kubectl get nodes -o wide
kubectl get pods --all-namespaces
kubectl get svc -o wide
kubectl describe pod -l app=image-classifier
kubectl logs -l app=image-classifier
kubectl top nodes / kubectl top pods
az group show --name RG_Kubernetes_MP
az aks show --resource-group RG_Kubernetes_MP --name MiClusterAKS

📝 Notas

Intenté desplegar una imagen con MXNet (modelo real) pero la suscripción y Cloud Shell lo impidieron
Recordar destruir recursos al terminar:

bashaz aks delete --name MiClusterAKS --resource-group RG_Kubernetes_MP --yes
az group delete --name RG_Kubernetes_MP --yes --no-wait
