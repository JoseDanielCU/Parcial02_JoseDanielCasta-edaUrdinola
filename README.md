# Parcial02_JoseDanielCasta-edaUrdinola
Parcial #2 Tópicos en Ing. Software 2025-2
## Explicación Moficiación de diseño

En caso de necesitar que este microservicio se comunique con otro servicio que en este caso almacene el  historial de cálculos en una base de datos externa tendriamos que tener un cliente HTTP que envie un POST al servicio que sea designado para almacenar la info cada vez que hagamos los calculos de la web.

Ahora tendriamos 2 servicios, un servicio encargado de hacer los cálculos de los factoriales y otro que se engargaria de la persistencia de la base de datos

Por fácilidad lo ideal seria comunicarlo todo por peticiones REST para que en caso de fallos tenga una mejor respuesta y no se bloquee el servicio
