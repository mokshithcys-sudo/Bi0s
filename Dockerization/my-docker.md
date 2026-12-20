# Dockerization of a Website Using Docker and MariaDB

Here i have used the same code as of my user_management website\
and also added its required dependencies into Docker containers \
so that it can run consistently across different environments.

Here i have used two containers :

1. Website container: Runs PHP using the Apache web server.
2. Database container: Runs MariaDB and stores application data.

Both containers communicate through a Docker-managed network.

The website is accessible through the browser using port 8080, \
while the database is accessible internally through the Dockers \
own  network.

The complete structure is :
```
project/
│
├── Dockerfile
├── compose.yaml
├── .env
│
├── database/
│   └── init.sql
│
└── website/
    ├── admin.php
    ├── db.php
    ├── index.php
    ├── login.php
    ├── logout.php
    ├── profile.php
    └── register.php
```

## Dockerfile

The code in Dockerfile is
```
FROM php:8.3-apache

RUN docker-php-ext-install pdo_mysql

COPY website/ /var/www/html/

EXPOSE 80
```

Here FROM php:8.3-apache Uses an official PHP image with Apache installed.

RUN docker-php-ext-install pdo_mysql installs the PHP extension required \
to communicate with MariaDB using PDO.

COPY website/ /var/www/html/  copies the website source files into Apache's document root.

EXPOSE 80 will make the port 80 be used by Apache inside the container.

In simple a Dockerfile defines how the website image is built.


## Database 

For database we need to create a table and also mention what it should contain\
For that i have given the required code in `database` file that is

```
CREATE TABLE IF NOT EXISTS users (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user',
    profile_pic VARCHAR(255) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

This script is build in such a way that for every new device it is used\
in a new database is created.

The given table contains:

- id: Unique number for each user.
- username: Stores the username.
- email: Stores the user's email address.
- password: Stores the hashed password.
- role: Defines the user's role, such as user or admin.
- profile_pic: Stores the profile picture filename.
- created_at: Records the account creation timestamp.

## .env file

The .env file is used to store environment variables, such as database passwords, \
usernames, API keys, and configuration values, separately from your main application \
configuration.

It contains:
```
DB_ROOT_PASSWORD=ROOT_PASSWORD
DB_PASSWORD=PASSWORD
```

And then the file permission is restricted using the command
```
chmod 600 .env
```

## Compose.yaml

`compose.yaml` is a configuration file used by Docker Compose to define \
and manage multiple Docker containers as one complete application.

In this project, i have two containers :
1. website – runs PHP and Apache.
2. db – runs MariaDB.

Instead of manually creating and configuring these containers separately, \
we can define everything in one file `compose.yaml`. 

For building a complete compose docker we use the command `docker compose up -d --build`
being the directory where all the required files are present.


But for that to run we need to use the command ` docker compose up -d ` \
in the directory containing both the dockers

The code in this file is 
```
services:
  website:
    build: .
    container_name: my-website
    ports:
      - "8080:80"
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: mariadb:11.8
    container_name: my-database
    environment:
      MARIADB_ROOT_PASSWORD: ${DB_ROOT_PASSWORD}
      MARIADB_DATABASE: user_management
      MARIADB_USER: phpuser
      MARIADB_PASSWORD: ${DB_PASSWORD}
    volumes:
      - db_data:/var/lib/mysql
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "healthcheck.sh", "--connect", "--innodb_initialized"]
      interval: 5s
      timeout: 5s
      retries: 10

volumes:
  db_data:
```

Here Website service are:

- Builds the website image using the Dockerfile.
- Creates a container named my-website.
- Maps host port 8080 to container port 80.
- Waits until the database passes its health check before starting.
- Restarts automatically unless manually stopped.

Database service are:

- Uses the MariaDB 11.8 image.
- Creates a database named user_management.
- Creates a database user named phpuser.
- Reads credentials from the .env file.
- Mounts the SQL initialization script.
- Uses a health check to verify database readiness.

Volumes

The db_data volume stores MariaDB data outside the container's writable \
layer. This allows database data to survive container replacement or removal.


Important Docker Commands Used

| **Command** | **Usage** |
|--|--|
| docker --version | Checks Docker version |
| docker compose version | Checks Compose version |
| sudo systemctl status docker |Checks Docker service status |
| docker ps | Lists running containers |
| docker compose config | Validates Compose configuration |
| docker compose up -d --build | Builds and starts the application |
| docker compose down | Stops and removes Compose containers and network |
| docker compose logs | Displays service logs |
| docker logs my-website | Displays website container logs |
| docker exec -it my-database mariadb -u phpuser -p user_management | Opens a MariaDB command-line session |








































