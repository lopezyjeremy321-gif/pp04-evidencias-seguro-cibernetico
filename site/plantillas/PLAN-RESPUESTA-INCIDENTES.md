# Plan de respuesta a incidentes · Incident response plan

Plantilla para pymes de 5 a 50 personas. Rellene lo que está entre [corchetes], imprímala y guarde una copia fuera de la red (si hay ransomware, el ordenador no estará disponible).
Template for 5–50-person businesses. Fill in the [brackets], print it and keep a copy off the network (during ransomware, computers will be unavailable).

> No es asesoría legal ni de seguros. Revise las obligaciones de aviso con su abogado y su póliza. / Not legal or insurance advice. Check notification duties with your counsel and your policy.

---

## Español

### 1. Quién decide
| Rol | Persona | Teléfono (fuera del correo de la empresa) | Suplente |
|---|---|---|---|
| Responsable del incidente (decide y habla con la aseguradora) | [nombre] | [teléfono] | [nombre] |
| Informática / MSP | [empresa y persona] | [teléfono 24 h] | |
| Aseguradora: línea de incidentes de la póliza | [aseguradora, n.º de póliza] | [teléfono] | |
| Abogado (privacidad / datos de salud) | [despacho] | [teléfono] | |
| Banco (fraude) | [banco] | [teléfono de fraude] | |

**Regla de oro:** llame primero a la línea de incidentes de la aseguradora. Muchas pólizas solo pagan a los proveedores que ellas aprueban.

### 2. Ransomware (archivos cifrados, nota de rescate)
1. **Desconecte** de la red los equipos afectados (cable y wifi). **No los apague**: se pierde evidencia.
2. Llame al responsable y a la aseguradora. **No pague ni contacte** a los atacantes.
3. Fotografíe la nota de rescate y las pantallas.
4. Cambie desde un equipo limpio las contraseñas de administrador y revise que el MFA siga activo.
5. Compruebe que la copia desconectada o inmutable está intacta **antes** de conectarla a nada.
6. Restaure siguiendo el registro de la última prueba de restauración. Anote horas y quién hace qué.
7. Con el abogado, valore si hay que avisar a pacientes, clientes o autoridades, y en qué plazo.

### 3. Correo comprometido o fraude de pagos (BEC)
1. Si se envió dinero: llame **ya** al banco para pedir la retirada. Las primeras horas cuentan.
2. Restablezca la contraseña, cierre todas las sesiones y revise el MFA de la cuenta.
3. Revise y borre las **reglas de reenvío** y los **permisos de aplicaciones** que no reconozca.
4. Avise por teléfono a los clientes o proveedores que pudieron recibir correos falsos.
5. Guarde la evidencia: cabeceras de los correos, registro de auditoría y capturas.

### 4. Verificación de pagos (prevención)
Todo cambio de cuenta bancaria, o todo pago nuevo por encima de [importe], se confirma **llamando a un número que ya teníamos**, nunca al que viene en el correo.

### 5. Después
- Reunión de 30 minutos: qué pasó, qué funcionó y qué cambiar.
- Actualice este plan y la lista de contactos.
- Simulacro de mesa una vez al año (una hora, con este documento).

---

## English

### 1. Who decides
| Role | Person | Phone (outside company email) | Backup |
|---|---|---|---|
| Incident lead (decides, talks to the insurer) | [name] | [phone] | [name] |
| IT / MSP | [company and person] | [24 h phone] | |
| Insurer: the policy's incident line | [insurer, policy no.] | [phone] | |
| Counsel (privacy / health data) | [firm] | [phone] | |
| Bank (fraud) | [bank] | [fraud line] | |

**Golden rule:** call the insurer's incident line first. Many policies only pay for vendors they approve.

### 2. Ransomware (encrypted files, ransom note)
1. **Disconnect** affected devices from the network (cable and Wi-Fi). **Do not power them off**: evidence is lost.
2. Call the incident lead and the insurer. **Do not pay or contact** the attackers.
3. Photograph the ransom note and screens.
4. From a clean device, change admin passwords and confirm MFA is still on.
5. Confirm the offline or immutable backup is intact **before** connecting it to anything.
6. Restore following the last restore-test record. Log times and who does what.
7. With counsel, decide whether patients, clients or authorities must be notified, and by when.

### 3. Compromised mailbox or payment fraud (BEC)
1. If money was sent: call the bank **now** to request a recall. The first hours matter.
2. Reset the password, sign out all sessions and check the account's MFA.
3. Review and delete unknown **forwarding rules** and **app permissions**.
4. Phone the clients or vendors who may have received fake emails.
5. Keep evidence: email headers, audit log, screenshots.

### 4. Payment verification (prevention)
Every bank-detail change, or any new payment above [amount], is confirmed **by calling a number we already had**, never the one in the email.

### 5. Afterwards
- 30-minute review: what happened, what worked, what to change.
- Update this plan and the contact list.
- Yearly tabletop exercise (one hour, with this document).
