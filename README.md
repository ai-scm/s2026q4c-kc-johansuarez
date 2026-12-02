
# Keycloak - Johan Suarez

## Descripción

Proyecto práctico de gestión de identidades y accesos (IAM) utilizando Keycloak como servidor de autenticación local, integrado con Google como proveedor externo de identidad.

Se desarrolló una aplicación dummy en Python con Flask que delega la autenticación a Keycloak mediante OpenID Connect (OIDC). Una vez autenticado, el usuario puede acceder a la aplicación y visualizar el mensaje `Hola Mundo, <usuario>`.

El objetivo es demostrar cómo centralizar la autenticación sin necesidad de implementar un sistema propio de gestión de credenciales.

## Tecnologías y dependencias

| Tecnología | Descripción |
|---|---|
| Keycloak | Gestión centralizada de identidades, usuarios, clientes y roles. |
| Docker Compose | Ejecución de Keycloak y persistencia de sus datos mediante volúmenes. |
| Google OAuth 2.0 | Proveedor externo de identidad. |
| Python | Lenguaje utilizado para desarrollar la aplicación dummy. |
| Flask | Framework ligero para gestionar rutas y sesiones. |
| Authlib | Implementación del flujo de autenticación OpenID Connect. |
| python-dotenv | Carga de variables de entorno desde el archivo `.env`. |
| Requests | Comunicación HTTP con Keycloak. |
| unittest | Validación automatizada del comportamiento de la aplicación. |

## Funcionalidades implementadas

- Instalación local de Keycloak mediante Docker.
- Persistencia de configuraciones y usuarios mediante volúmenes.
- Creación del realm `demo-realm`.
- Registro del cliente confidencial `dummy-app`.
- Configuración de los roles `user` y `app-admin`.
- Integración de Google como Identity Provider.
- Autenticación mediante Authorization Code Flow con PKCE.
- Gestión de sesiones en Flask.
- Importación automática de la configuración inicial del realm.
- Pruebas automatizadas de autenticación y sesiones.

## Flujo de autenticación

1. El usuario accede a la aplicación Flask.
2. Flask redirige al usuario hacia Keycloak.
3. El usuario selecciona Google como proveedor de identidad.
4. Google autentica al usuario y devuelve el control a Keycloak.
5. Keycloak emite los tokens correspondientes mediante el flujo OIDC.
6. Flask valida la identidad y establece una sesión.
7. La aplicación muestra el mensaje `Hola Mundo, <usuario>`.

La aplicación no almacena ni gestiona las contraseñas de los usuarios.

## Estructura del proyecto

```text
.
├── app/
│   ├── __init__.py
│   ├── auth.py
│   └── config.py
├── config/
│   └── keycloak/
│       └── demo-realm-realm.json
├── tests/
│   └── test_app.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Requisitos previos

- Python.
- Docker y Docker Compose.
- Git.
- Cuenta de Google.
- Conexión a Internet para la autenticación con Google.

## Instalación y ejecución

### 1. Clonar el repositorio

Clonar el repositorio e ingresar en el directorio del proyecto.

### 2. Configurar Google OAuth 2.0

Acceder a [Google Cloud Console](https://console.cloud.google.com/) y realizar los siguientes pasos:

1. Crear un proyecto en Google Cloud.
2. Configurar Google Auth Platform.
3. Seleccionar una audiencia externa.
4. Crear un cliente OAuth 2.0 de tipo Web application.
5. Registrar la siguiente URI de redirección:

```text
http://localhost:8080/realms/demo-realm/broker/google/endpoint
```

6. Obtener el Client ID y Client Secret generados.
7. Agregar la cuenta como usuario de prueba si es necesario.

Los permisos utilizados corresponden únicamente a la información básica del usuario: `openid`, `email` y `profile`.

### 3. Configurar las variables de entorno

Crear el archivo `.env` a partir de la plantilla:

```powershell
Copy-Item .env.example .env
```

Configurar las siguientes variables con los valores correspondientes:

```dotenv
# Keycloak
KEYCLOAK_ADMIN_USERNAME=admin
KEYCLOAK_ADMIN_PASSWORD=your-password
KEYCLOAK_PORT=8080
KEYCLOAK_CLIENT_SECRET=your-keycloak-secret

# Google Identity Provider
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Flask
FLASK_SECRET_KEY=your-flask-secret

# OpenID Connect
KEYCLOAK_URL=http://localhost:8080
KEYCLOAK_REALM=demo-realm
KEYCLOAK_CLIENT_ID=dummy-app
KEYCLOAK_REDIRECT_URI=http://localhost:5000/callback
```

Para generar secretos aleatorios se puede utilizar el siguiente comando:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Generar un valor diferente para `FLASK_SECRET_KEY` y `KEYCLOAK_CLIENT_SECRET`.

### 4. Levantar Keycloak

```powershell
docker compose up -d
```

Verificar el estado del contenedor:

```powershell
docker compose ps
docker compose logs -f keycloak
```

Acceder a la consola de administración:

http://localhost:8080/admin

Durante el primer inicio, Keycloak importará automáticamente el realm, el cliente, los roles y el proveedor de identidad definidos en el archivo JSON.

### 5. Crear el entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
pip install -r requirements.txt
```

### 6. Ejecutar la aplicación

```powershell
python -m flask --app app run --port 5000
```

Acceder desde el navegador a:

http://localhost:5000

Seleccionar Google en la pantalla de autenticación de Keycloak e iniciar sesión.

Resultado esperado:

```text
Hola Mundo, Nombre del Usuario
```

## Pruebas

Para ejecutar las pruebas automatizadas:

```powershell
python -m unittest discover -s tests -v
```

Las pruebas validan cinco escenarios:

- Acceso sin autenticación.
- Acceso con una sesión válida.
- Callback de autenticación exitoso.
- Callback con error de autenticación.
- Callback sin información válida del usuario.

También se contempla la validación manual del flujo completo con Google, la persistencia de datos y la reproducibilidad de la configuración.

## Persistencia y configuración

Los datos de Keycloak se almacenan en el directorio local `keycloak_data/`, permitiendo conservar usuarios y configuraciones incluso después de eliminar o recrear el contenedor.

La configuración inicial del realm se encuentra versionada en `config/keycloak/demo-realm-realm.json`, sin incluir credenciales privadas.

Keycloak importa esta configuración cuando el realm no existe. Los cambios posteriores en el JSON o en los secretos no se aplican automáticamente a un realm existente.

