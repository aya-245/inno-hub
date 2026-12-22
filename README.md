# Inno Hub

## Overview

This repository contains the Python, Django and Postgres backend for Inno Hub

## Technologies Used
- Python
- Django
- Postgres

## Features
- User registration
- User login and logout
- Authentication middleware
- CRUD API endpoints



## Getting Started


### Prerequisites

Install:
- python
- postgres

### Installation

### 1. Clone the repository

```bash
git clone https://github.com/aya-245/inno-hub
cd inno-hub
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_USER=your-database-userName
DB_PASSWORD=your-database-password
SECRET_KEY=super-secret-password-only-you-know
```


### 4. Make the migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run the server:
```bash
python manage.py runserver
```



## Database Models
1. CustomUser

| Field    | Type         | Description                                           |
|----------|--------------|-------------------------------------------------------|
| cpr      | CharField    | Unique user ID number                                 |
| name     | CharField    | User's full name                                      |
| email    | EmailField   | User's email address                                  |
| role     | CharField    | User's assigned role                                  |
| accepted | BooleanField | Indicates whether the user's role request is approved |

2. Competition

| Field              | Type       | Description                    |
|--------------------|------------|--------------------------------|
| name               | CharField  | Competition name               |
| location           | CharField  | Competition location           |
| location_url       | URLField   | Competition location URL       |
| start_date         | DateField  | Competition start date         |
| end_date           | DateField  | Competition end date           |
| description        | TextField  | Competition description        |
| comp_image         | ImageField | Competition image              |
| comp_status        | CharField  | Competition status             |
| comp_Admin         | ForeignKey | Assigned competition admin     |
| organizing_company | CharField  | Competition organizing company |

3. Team

| Field               | Type                 | Description               |
|---------------------|----------------------|---------------------------|
| name                | CharField            | Team name                 |
| number_of_members   | PositiveIntegerField | Number of team members    |
| leader              | ForeignKey           | Team leader               |
| competition_id      | ForeignKey           | Associated competition    |
| project_title       | CharField            | Project title             |
| project_description | TextField            | Project description       |
| accepted_status     | CharField            | Project approval status   |
| total_points        | PositiveIntegerField | Total evaluation points   |
| booth_number        | PositiveIntegerField | Assigned exhibition booth |

4. Member

| Field      | Type       | Description           |
|------------|------------|-----------------------|
| member_cpr | ForeignKey | Associated member CPR |
| team_id    | ForeignKey | Associated team ID    |

5. Award

| Field          | Type       | Description             |
|----------------|------------|-------------------------|
| competition_id | ForeignKey | Associated competition  |
| name           | CharField  | Award name              |
| team_id        | ForeignKey | Winning team (optional) |

6. Criteria

| Field          | Type                 | Description                      |
|----------------|----------------------|----------------------------------|
| criteria       | TextField            | Evaluation criterion             |
| max_rating     | PositiveIntegerField | Maximum rating for the criterion |
| competition_id | ForeignKey           | Associate competition ID         | 

7. Evaluation

| Field       | Type                 | Description                     |
|-------------|----------------------|---------------------------------|
| criteria_id | ForeignKey           | Associated evaluation criterion |
| team_id     | ForeignKey           | Evaluated team                  |
| judge_id    | ForeignKey           | Judge submitting the evaluation |
| rating      | PositiveIntegerField | Rating given by the judge       |

8. Team Assigned Judges

| Field    | Type                 | Description      |
|----------|----------------------|------------------|
| judge_id | PositiveIntegerField | Judge ID         |
| team_id  | PositiveIntegerField | Assigned team ID |
### User

| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `username`  | String | Required, unique, trimmed   |
| `email`     | String | Required, unique, lowercase |
| `password`  | String | Required, hashed            |
| `role`      | String | `user` or `admin`           |
| `created_at` | Date   | Generated automatically     |
| `updated_at` | Date   | Generated automatically     |

One table for each model


## User Stories



## Entity Relationships

Add your ERD image here: