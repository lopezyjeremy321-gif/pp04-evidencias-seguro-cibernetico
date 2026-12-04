---
title: "Evidencias del seguro cibernético para M365 | Jeiperd"
description: "Responda el cuestionario del seguro cibernético con pruebas: MFA, administradores y reenvíos (solo lectura) y plan de incidentes. Desde US$600. Escríbame."
url: "https://pp04-evidencias-seguro-cibernetico.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

## Por qué importa

- Las aseguradoras ya piden MFA, EDR, copias restaurables y plan de incidentes, y cada vez más lo verifican en lugar de fiarse de una casilla.
- Un caso verificado: la aseguradora de la ciudad de Hamilton (Canadá) negó unos 5 millones de dólares canadienses en reclamaciones tras el ransomware de febrero de 2024, porque la causa raíz fue un MFA incompleto; la ciudad asumió todo el costo de recuperación, unos 18,3 millones (CBC, Global News).
- Una respuesta equivocada en el cuestionario puede costar más que la propia brecha.

## Demo: «Clínica Dental Brisa (demo)»

Un inquilino de Microsoft 365 sintético de una clínica dental inventada en Florida, con 18 usuarios, exportado en los formatos reales de Graph y Exchange Online. Sembrado a propósito: usuarios sin MFA, un administrador sin MFA, reenvíos a buzones personales, MFA para todos solo en modo informe y RDP abierto a Internet. Cifras de verificacion/resultados.json.

**4**usuarios sin MFA detectados (1 es administrador global)

**2**reglas que reenvían correo a buzones externos

**32**preguntas de aseguradora con su evidencia

**5 / 5**criterios de aceptación cumplidos

Cada pregunta del cuestionario con su estado actual, evidencia y arreglo
| N.º | Pregunta | Estado | Evidencia | Arreglo |
| Q01 | ¿Se exige MFA para acceder al correo electrónico, también desde la web y el móvil? | Parcial | La política «MFA para todos» existe pero está en modo informe: no se aplica.comprobado de forma automática | Pasar la política «MFA para todos» de modo informe a activada, después de registrar el MFA de todos. |
| Q02 | ¿Todos los usuarios tienen un segundo factor registrado? | No cumple | 4 de 18 usuarios activos sin MFA: recepcion, jose.ortiz, mateo.gil, it.externo.comprobado de forma automática | Registrar Microsoft Authenticator a cada usuario de la lista (15 minutos por persona, en persona). |
| Q03 | ¿Se exige MFA a todas las cuentas con privilegios de administración? | No cumple | Administrador sin MFA registrado: it.externo (Global Administrator). La política de MFA para administradores le pedirá registrarlo, y quien tenga su contraseña podría hacerlo antes.comprobado de forma automática | Registrar MFA resistente al phishing (llave FIDO2 o passkey) en cada cuenta de administrador hoy mismo. |
| Q04 | ¿Se exige MFA para todo acceso remoto a la red (VPN, escritorio remoto, herramientas de soporte)? | No cumple | El software dental se administra por escritorio remoto (RDP) directo, sin VPN ni MFA.declaración del cliente | VPN o puerta de enlace con MFA para todo acceso remoto; nada de RDP directo. |
| Q05 | ¿Está bloqueada la autenticación heredada (POP, IMAP, SMTP básico) que se salta el MFA? | No cumple | La política que bloquea la autenticación heredada existe pero está desactivada.comprobado de forma automática | Activar la política de acceso condicional que bloquea la autenticación heredada. |
| Q06 | ¿Cuántas cuentas tienen privilegios de administrador global y están separadas de las cuentas de uso diario? | Parcial | 2 administradores globales: admin.brisa, it.externo; sin MFA: it.externo.comprobado de forma automática | Dejar 2 administradores globales con cuentas solo de administración; el proveedor, con un rol menor y MFA. |
| Q07 | ¿Se desactivan las cuentas de quienes dejan la empresa el mismo día? | Parcial | Hay lista de baja, pero la cuenta de una recepcionista que salió en 2025 seguía con licencia hasta el mes pasado.declaración del cliente | Desactivar la cuenta y quitar la licencia el último día; revisar la lista cada mes. |
| Q08 | ¿Usa el personal un gestor de contraseñas aprobado? | No cumple | Las contraseñas compartidas están en una hoja de cálculo.declaración del cliente | Gestor de contraseñas de empresa (Bitwarden, 1Password) con bóvedas compartidas. |
| Q09 | ¿Hay reglas que reenvían correo a buzones externos? | No cumple | 2 reglas reenvían a buzones externos: facturacion → cobros.brisa@outlook.example; recepcion → recepcion.brisa@gmail.example.comprobado de forma automática | Borrar las reglas de reenvío a buzones personales y avisar a cada persona del motivo. |
| Q10 | ¿Está bloqueado el reenvío automático de correo fuera de la organización? | No cumple | La política de correo saliente permite reenviar fuera (AutoForwardingMode = On).comprobado de forma automática | Poner AutoForwardingMode en Off en la política de correo saliente. |
| Q11 | ¿Tiene el dominio SPF, DKIM y DMARC con política de cuarentena o rechazo? | Parcial | SPF ok, DKIM brecha, DMARC p=none.comprobado de forma automática | Activar la firma DKIM y subir DMARC a p=quarantine tras revisar los informes (ver el laboratorio DMARC, PP02). |
| Q12 | ¿Se filtra el correo entrante contra phishing, adjuntos y enlaces maliciosos? | Cumple | Microsoft Defender para Office 365 Plan 1 incluido en Business Premium.declaración del cliente | — |
| Q13 | ¿Está activado el registro de auditoría del correo y de la cuenta de Microsoft 365 o Google? | Cumple | Auditoría unificada activada.comprobado de forma automática | — |
| Q14 | ¿Tienen todos los equipos y servidores un EDR (detección y respuesta) gestionado? | Parcial | Defender para Empresas en 15 de 18 equipos; faltan el PC de rayos X y dos portátiles.declaración del cliente | Instalar el EDR en los equipos que faltan, también el del rayos X. |
| Q15 | ¿Se aplican los parches críticos en 14 días o menos? | Parcial | Windows Update automático en los puestos; el servidor se parchea a mano cada mes.declaración del cliente | Parches automáticos también en el servidor, con ventana semanal. |
| Q16 | ¿Hay sistemas sin soporte del fabricante (fin de vida)? | No cumple | El PC del rayos X sigue con Windows 10 sin ESU (fin de soporte: 14 de octubre de 2025).declaración del cliente | Comprar ESU o aislar el equipo en su propia red sin Internet. |
| Q17 | ¿Están cifrados los discos de los portátiles? | Parcial | BitLocker en 10 de 12 portátiles.declaración del cliente | BitLocker en todos los portátiles, con la clave guardada en Entra ID. |
| Q18 | ¿Existe un inventario actualizado de equipos y software? | Parcial | Inventario en hoja de cálculo, actualizado en marzo.declaración del cliente | Inventario automático desde Intune/Defender. |
| Q19 | ¿Hay escritorio remoto (RDP) u otros servicios de administración abiertos a Internet? | No cumple | Abierto a Internet según datos públicos: 3389: RDP (escritorio remoto).comprobado de forma automática | Cerrar el puerto 3389 a Internet y dar acceso remoto por VPN o puerta de enlace con MFA. |
| Q20 | ¿Usan los servicios públicos TLS actual con certificados vigentes? | Parcial | TLSv1.3, pero el certificado caduca en 17 días.comprobado de forma automática | Renovar el certificado o activar la renovación automática. |
| Q21 | ¿Cómo acceden los proveedores (software dental, informática) a sus sistemas, y con MFA? | No cumple | El proveedor del software dental entra por RDP y el de informática por TeamViewer desatendido, ambos sin MFA.declaración del cliente | Acceso de proveedores solo por una herramienta con MFA y sesiones grabadas. |
| Q22 | ¿Se hacen copias de seguridad de los datos críticos al menos una vez al día? | Cumple | Copia diaria de la base de datos del software dental al NAS (Veeam).declaración del cliente | — |
| Q23 | ¿Hay una copia desconectada de la red o inmutable? | No cumple | El NAS está en la misma red y dominio; no hay copia desconectada ni inmutable.declaración del cliente | Una copia fuera de la red: almacenamiento inmutable en la nube o disco rotado fuera de la clínica. |
| Q24 | ¿Se hacen copias del correo y los archivos de Microsoft 365 / Google Workspace? | No cumple | No hay copia del correo ni de OneDrive fuera de Microsoft.declaración del cliente | Copia del correo y de OneDrive con un servicio de copia de Microsoft 365. |
| Q25 | ¿Se ha probado una restauración completa en los últimos 12 meses? ¿Cuánto tardó? | Cumple | Prueba del 2026-11-20: Base de datos del software dental (citas, fichas, facturación) desde la copia del NAS de la noche anterior; 47 minutos; verificada por Ana Pérez, gerente (demo).comprobado de forma automática | — |
| Q26 | ¿Recibe el personal formación en seguridad al menos una vez al año? | No cumple | No hubo formación en los últimos 12 meses.declaración del cliente | Formación anual de 45 minutos en español e inglés, con constancia de asistencia. |
| Q27 | ¿Se hacen simulaciones de phishing? | No cumple | Nunca.declaración del cliente | Simulación trimestral con el simulador de Defender incluido en la licencia. |
| Q28 | ¿Existe un plan de respuesta a incidentes escrito y probado? | No cumple | No hay plan escrito. Se entrega la plantilla de este paquete para completarla.declaración del cliente | Completar la plantilla del plan (plantillas/) y hacer un simulacro de mesa de una hora. |
| Q29 | ¿Se confirman por teléfono, con un número conocido, los cambios de cuenta bancaria y los pagos nuevos? | No cumple | Los cambios de cuenta de proveedores se aceptan por correo.declaración del cliente | Regla escrita: todo cambio de cuenta se confirma llamando a un número ya conocido. |
| Q30 | ¿Saben a quién llamar (aseguradora, abogado, informática) si hay un incidente? | Parcial | Se conoce el teléfono de la aseguradora; no el del abogado ni el del proveedor de respuesta.declaración del cliente | Lista de contactos de incidente impresa y en el plan. |
| Q31 | ¿Cuántos registros de datos personales o de salud guardan, y dónde? | Cumple | Unos 6.200 pacientes en el software dental (servidor local) y radiografías en el NAS.declaración del cliente | — |
| Q32 | ¿Qué proveedores críticos guardan datos suyos, y tienen contrato con cláusulas de seguridad? | Parcial | Contrato con el proveedor del software dental; sin cláusulas de seguridad con el de informática.declaración del cliente | Añadir cláusulas de seguridad y aviso de incidentes a los contratos. |

### Descargas

- [Paquete de evidencias en español (PDF)](https://pp04-evidencias-seguro-cibernetico.vercel.app/informes/paquete_es.pdf)
- [Paquete de evidencias en inglés (PDF)](https://pp04-evidencias-seguro-cibernetico.vercel.app/informes/paquete_en.pdf)
- [Plantilla de plan de respuesta a incidentes ES/EN](https://pp04-evidencias-seguro-cibernetico.vercel.app/plantillas/PLAN-RESPUESTA-INCIDENTES.md)
- [Video de 70 segundos (con texto en pantalla)](https://pp04-evidencias-seguro-cibernetico.vercel.app/media/demo.mp4)

### También probado con un dominio real

Las comprobaciones externas (SPF, DKIM, DMARC, TLS y datos públicos de puertos) se ejecutaron sobre jeiperdservices.com, el dominio de Jeremy: SPF ok, DKIM ok, DMARC ok (p=quarantine), TLS ok, puertos de riesgo abiertos: ninguno.

## Cómo funciona

- El administrador del cliente aprueba una aplicación de solo lectura (Microsoft Graph) o un token (Google Admin SDK). La configuración de Exchange se exporta solo con cmdlets Get-*.
- Los parsers leen quién tiene MFA, quién es administrador, el acceso condicional (y si se aplica o solo informa), las reglas de reenvío y la auditoría.
- Comprobaciones externas pasivas del dominio: SPF, DKIM, DMARC, TLS y datos públicos de puertos expuestos (no se escanea nada).
- El cliente registra una prueba de restauración y responde lo que no se puede leer de forma automática (EDR, copias, formación, pagos), cada cosa con su adjunto.
- Cada pregunta de la aseguradora recibe su estado, la evidencia y el arreglo, en un PDF en español e inglés, más una plantilla de plan de respuesta a incidentes.

### Para quién es

El gerente de una clínica dental de Florida que debe renovar su póliza y acaba de recibir un cuestionario de 40 preguntas. Se vende como segundo paso, o a través de su proveedor de informática o su corredor, nunca en frío: necesita el consentimiento del administrador.

## Precio

Paquete de evidencias hasta 50 usuarios: desde US$600, con la guía de la prueba de restauración y la plantilla del plan de incidentes rellenada con usted. MSP: tarifa de marca blanca por inquilino.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Lo que esto no es

- No es asesoría de seguros ni garantiza cobertura. Documenta el estado técnico en una fecha; qué responder lo decide el cliente con su corredor.
- Solo lectura. Nunca un permiso que escriba. Las credenciales van en .env, nunca en el repositorio; los datos de clientes no entran en git.
- La clínica, sus usuarios y su dominio son inventados; no se usó ningún inquilino real. Los conectores en vivo están escritos y probados con pruebas unitarias, pero todavía no se han ejecutado contra un inquilino real.

[GitHub](https://github.com/lopezyjeremy321-gif/pp04-evidencias-seguro-cibernetico)

## Preguntas frecuentes

### ¿Cuánto cuesta un paquete de evidencias para el seguro cibernético de una empresa pequeña?

Desde US$600 hasta 50 usuarios, con la guía de la prueba de restauración y la plantilla del plan de incidentes rellenada con usted. Los MSP tienen una tarifa de marca blanca por inquilino.

### ¿La revisión de evidencias necesita permisos de escritura en nuestro Microsoft 365 o Google Workspace?

No. Su administrador aprueba una aplicación de solo lectura (Microsoft Graph) o un token (Google Admin SDK), la configuración de Exchange se exporta solo con cmdlets Get-* y nunca se usa un permiso que escriba.

### ¿Qué tengo que aportar para el paquete de evidencias del seguro cibernético además del consentimiento del administrador?

Una prueba de restauración registrada y las respuestas a lo que no se puede leer de forma automática, como EDR, copias, formación y pagos, cada cosa con su adjunto.

### ¿El paquete de evidencias asegura que el seguro cubra mi siniestro cibernético?

No. No es asesoría de seguros ni promete cobertura; documenta el estado técnico en una fecha, y qué responder lo decide usted con su corredor.

### ¿La comprobación del dominio escanea mi red en busca de puertos abiertos?

No. Las comprobaciones externas de SPF, DKIM, DMARC, TLS y puertos expuestos son pasivas y usan datos públicos; no se escanea nada.

### ¿Clínica Dental Brisa es un cliente real?

No. La clínica, sus usuarios y su dominio son inventados y no se usó ningún inquilino real; los conectores en vivo tienen pruebas unitarias, pero todavía no se han ejecutado contra un inquilino real.

### ¿Qué es un paquete de evidencias para el seguro cibernético, dicho en simple?

Es un PDF que toma cada pregunta típica de la aseguradora y muestra el estado real, la evidencia y la brecha con su arreglo. Se arma con comprobaciones de solo lectura de Microsoft 365 o Google Workspace y de su dominio.

### ¿Para quién es el paquete de evidencias del seguro cibernético?

Para empresas de 5 a 50 personas, sus proveedores de informática y sus corredores de seguros. El caso típico es el gerente de una clínica que renueva la póliza y acaba de recibir un cuestionario de seguridad largo.

### ¿Qué configuración de Microsoft 365 lee la revisión de evidencias?

Quién tiene MFA registrado, quién tiene roles de administrador, las políticas de acceso condicional y si están aplicadas, las reglas de reenvío de los buzones, la política de reenvío saliente y el registro de auditoría.

### ¿El paquete de evidencias funciona con Google Workspace o solo con Microsoft 365?

Con los dos: Microsoft 365 mediante una aplicación de Graph de solo lectura y Google Workspace mediante un token de solo lectura del Admin SDK. Probar el conector de Workspace con un dominio de prueba sigue pendiente.

### ¿Por qué una política de MFA en modo informe cuenta solo como parcial?

El modo informe registra lo que haría la política pero no la aplica, así que la gente puede seguir entrando sin MFA. Es un error común, por eso el paquete lo marca como parcial y no como cumple.

### ¿Por qué se marca un administrador sin MFA aunque exista una política de MFA para administradores?

Si el administrador no tiene ningún método registrado, quien tenga la contraseña puede registrar el suyo primero. El paquete lo marca como no cumple y propone MFA resistente al phishing, como una llave FIDO2 o una passkey.

### ¿Por qué importan al seguro las reglas que reenvían correo a buzones personales?

Sacan correo de la empresa, quizá con datos de pacientes o de cobros, fuera de su control, y los atacantes suelen crearlas tras tomar un buzón. El paquete lista cada regla encontrada y a dónde reenvía.

### ¿Qué es la autenticación heredada y por qué una pyme debería bloquearla?

Son protocolos antiguos como POP, IMAP y SMTP básico que no pueden pedir MFA, así que basta una contraseña robada para entrar. El paquete comprueba si la política que los bloquea está encendida.

### ¿El paquete de evidencias revisa SPF, DKIM y DMARC de mi dominio?

Sí. Lee sus registros DNS públicos e indica si DMARC está en cuarentena o rechazo; una política p=none aparece como parcial, con los pasos para avanzar.

### ¿Cómo sabe el paquete si el escritorio remoto está abierto a internet sin escanearme?

Consulta datos públicos de puertos expuestos en Shodan InternetDB, así que no se envía nada a su red. En la demo encontró RDP abierto en el puerto 3389.

### ¿Qué revisa la comprobación de TLS de mi sitio público?

Abre una conexión TLS normal e informa de la versión del protocolo y de cuántos días de validez le quedan a la credencial TLS del sitio. En la demo el protocolo estaba bien, pero solo le quedaban 17 días.

### ¿Qué preguntas de la aseguradora se comprueban solas y cuáles respondo yo?

De las 32 preguntas, 12 se comprueban de forma automática con las exportaciones y las comprobaciones externas. El resto, como EDR, copias, formación y verificación de pagos, es su declaración con un adjunto.

### ¿Cómo distingue el informe lo comprobado de lo que yo declaré?

Cada respuesta lleva la etiqueta comprobado de forma automática o declaración del cliente, para que su corredor vea qué evidencia salió directamente de los sistemas.

### ¿Las 32 preguntas están copiadas del formulario de una aseguradora concreta?

No. Son una redacción propia de lo que suelen preguntar los cuestionarios para pymes, agrupada por temas, y el formulario de cada aseguradora se relaciona con ellas.

### ¿Qué temas cubren las preguntas de la aseguradora en el paquete?

MFA, cuentas, correo, equipos, red, copias, personas, incidentes y datos: desde las cuentas de administrador y los parches hasta las copias desconectadas y la confirmación telefónica de cambios bancarios.

### ¿Qué es una prueba de restauración y cómo la registro para la aseguradora?

Se restauran datos reales desde una copia y se anota qué se restauró, de qué copia, cuánto tardó y quién lo comprobó. En la demo, la base de datos del software de la clínica se restauró en 47 minutos.

### ¿Por qué las aseguradoras preguntan por copias desconectadas o inmutables?

El ransomware suele intentar cifrar o borrar las copias que alcanza en la misma red. Una copia fuera de la red o en almacenamiento inmutable sobrevive a eso, así que el paquete marca brecha si su única copia está en la misma red.

### ¿Necesito una copia aparte del correo y los archivos de OneDrive de Microsoft 365?

El paquete lo pregunta y marca una brecha cuando el correo y los archivos no tienen copia fuera de Microsoft. El arreglo propuesto es un servicio de copias para Microsoft 365.

### ¿Qué incluye la plantilla del plan de respuesta a incidentes?

Quién decide y a quién llamar, pasos para ransomware y para correo comprometido o fraude de pagos, una regla de verificación de pagos y qué hacer después. Está pensada para imprimirla y guardarla fuera de la red.

### ¿Por qué hay que confirmar por teléfono los cambios de cuenta bancaria?

El fraude de pagos suele empezar con un correo que pide cambiar la cuenta de un proveedor. Una regla escrita de llamar a un número que ya tenía, nunca al del correo, es un control sencillo que los cuestionarios preguntan.

### ¿Qué es un EDR y el paquete comprueba que lo tengamos en los equipos?

Un EDR, detección y respuesta en equipos, vigila los dispositivos en busca de comportamiento malicioso. Hoy el paquete lo registra como su declaración con adjunto; leerlo directamente de Defender for Business está pendiente.

### ¿Ustedes aplican los arreglos en nuestro inquilino o solo nos dicen qué cambiar?

La revisión es de solo lectura, así que cada brecha trae un arreglo concreto que aplica usted o su proveedor de informática, como pasar una política de modo informe a activada o borrar una regla de reenvío.

### ¿Mi proveedor de informática puede revender el paquete de evidencias con su marca?

Sí. Los MSP tienen una tarifa de marca blanca por inquilino, y el paquete está pensado para llegar a los clientes a través de su proveedor de informática o su corredor.

### ¿Por qué el paquete de evidencias no se vende en frío a las empresas?

Necesita que un administrador del inquilino apruebe una aplicación de solo lectura, así que funciona mejor como segundo paso, presentado por alguien de confianza como su proveedor de informática o su corredor.

### ¿Dónde se guardan las credenciales de la aplicación de solo lectura?

En un archivo .env local, nunca en el repositorio, y los datos del cliente se quedan fuera de git.

### ¿Podemos quitar el acceso de solo lectura cuando el paquete esté terminado?

Sí. Su administrador puede retirar el consentimiento de la aplicación desde el centro de administración cuando quiera; el informe entregado no depende de mantener ese acceso.

### ¿La revisión de evidencias cambia algún ajuste de nuestro Microsoft 365?

No. Los conectores solo envían peticiones GET y la exportación de Exchange solo ejecuta cmdlets Get-*, y las pruebas unitarias comprueban que el conector nunca envía otra cosa.

### ¿Qué tiene que hacer exactamente nuestro administrador para la revisión de Microsoft 365?

Aprobar la aplicación de Graph de solo lectura y ejecutar el script de exportación de Exchange, que solo usa cmdlets Get-*. Todo lo demás se lee del inquilino en la nube y de los datos públicos del dominio.

### ¿Puedo ver un paquete de evidencias de ejemplo antes de pedir uno?

Sí. La página tiene el paquete de la clínica de la demo en PDF en español e inglés, la plantilla del plan de incidentes y un video de 70 segundos.

### ¿La comprobación del dominio se ha probado con un dominio real?

Sí, con jeiperdservices.com, el dominio de Jeremy: SPF, DKIM y TLS estaban bien, DMARC estaba en cuarentena y no había puertos de riesgo abiertos.

### ¿Qué encontró la demo en el inquilino de la clínica dental inventada?

4 de 18 usuarios activos sin MFA, uno de ellos administrador global, 2 reglas que reenvían a buzones personales, MFA para todos solo en modo informe y RDP abierto. Resultado: 5 preguntas cumplen, 11 parcial y 16 no cumplen.

### ¿Las cuentas deshabilitadas y los invitados cuentan como usuarios sin MFA?

No. Las cuentas deshabilitadas y los invitados se ignoran, así que no inflan el número de usuarios sin MFA.

### ¿El paquete registra cuántos datos de pacientes o personales guardamos?

Sí, como declaración suya: cuántos registros personales o de salud tiene y dónde. En la demo, unos 6.200 pacientes en el software de la clínica, en un servidor local.

### ¿Qué dice el paquete de un PC viejo con Windows 10 que maneja un equipo médico?

Se marca como sistema sin soporte del fabricante si no tiene actualizaciones extendidas. El arreglo propuesto es comprar ESU o aislar el equipo en su propia red sin internet.

### ¿Cómo aparece en el paquete el acceso remoto de los proveedores?

Usted declara cómo se conectan. En la demo, el RDP directo y el TeamViewer desatendido sin MFA salieron como no cumple, con el arreglo de usar una herramienta con MFA y sesiones grabadas.

### ¿El código del paquete de evidencias es abierto?

Sí, el código está publicado en GitHub con licencia MIT.

### ¿El paquete de evidencias viene en español y en inglés?

Sí. Recibe el paquete en los dos idiomas, y la plantilla del plan de incidentes también es bilingüe.

### ¿Cómo pido un paquete de evidencias y en qué zona horaria trabajas?

Reserve una llamada de 15 minutos desde la página o escriba a jeremy@jeiperdservices.com. Trabajo desde la República Dominicana, UTC-4.

### ¿Puedo cancelar el paquete de evidencias después de pagar?

Sí. Si cancela antes de empezar el trabajo se devuelve lo pagado menos las comisiones del procesador de pago; una vez empezado, se cobra el trabajo hecho hasta ese día.

### ¿Qué pasa con los datos de nuestro inquilino después de entregar el paquete?

Se usan solo para el trabajo acordado, no se publican ni se guardan en repositorios públicos, y se borran 30 días después de terminar salvo que pida otra cosa por escrito.

### ¿Un paquete de evidencias me baja la prima del seguro cibernético?

Nadie puede prometer eso; la prima la decide la aseguradora. El paquete documenta su estado técnico en una fecha para que usted y su corredor respondan el cuestionario con evidencia.

### ¿Qué hago si ya marqué sí en una pregunta donde el ajuste es solo parcial?

Es justo el caso que el paquete busca detectar, porque una respuesta equivocada puede costar más que la brecha. Hable con su corredor sobre cómo corregirla; esto no es asesoría de seguros ni legal.

### ¿Algún corredor de seguros ha revisado las 32 preguntas?

Todavía no. Que un corredor o un MSP confirme que las preguntas coinciden con los formularios que ven figura como pendiente en el repositorio.

### ¿Cuánto se tarda en arreglar a los usuarios sin MFA?

En la lista de arreglos de la demo, registrar Microsoft Authenticator lleva unos 15 minutos por usuario, en persona. La política se activa cuando todos se han registrado.
