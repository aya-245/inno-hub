# Inno Hub

## Overview

Inno Hub is a platform that allows organizations to manage innovation competitions, register participating teams, review project submissions, assign judges, evaluate projects, and manage awards.

It provides different dashboards and functionalities based on user roles.

## Technologies Used
- Python
- Django
- Postgres

## Features

- User registration and login
- Role-based access control
- User role requests and approval
- Competition management (Create, Read, Update, Delete)
- Team and project registration
- Project approval and rejection
- Judge management
- Judge assignment to teams
- Project evaluation and scoring
- Award management
- Separate dashboards for different user roles
- Competition and team management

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

| Field    | Type                    | Rules                                                           |
|----------|-------------------------|-----------------------------------------------------------------|
| cpr      | PositiveIntegerField    | max_length=9, unique=True                                       |
| name     | CharField               | max_length=100                                                  |
| email    | EmailField              | required=True, unique=True                                      |
| password | PasswordField           | required=True, hashed=True                                      |
| role     | CharField               | max_length=20, choices=Roles.choices, default=Roles.PARTICIPANT |
| accepted | BooleanField            | default=False                                                   |

2. Competition

| Field              | Type        | Rules                                                      |
|--------------------|-------------|------------------------------------------------------------|
| name               | CharField   | max_length=150                                             |
| location           | CharField   | max_length=150                                             |
| location_url       | URLField    | required=True, unique=True                                 |
| start_date         | DateField   | required=True, unique=True                                 |
| end_date           | DateField   | required=True, unique=True                                 |
| description        | TextField   | required=True, unique=True                                 |
| comp_image         | ImageField  | upload_to='event_images/', blank=True, null=True           |
| comp_status        | CharField   | max_length=50, choices=Status.choices, default=Status.OPEN |
| comp_Admin         | ForeignKey  | get_user_model(), on_delete=models.SET_NULL, null=True, related_name='competitions_created'|
| organizing_company | CharField  | max_length=50                                               |

3. Team

| Field               | Type                 | Rules                                                |
|---------------------|----------------------|------------------------------------------------------|
| name                | CharField            | max_length=100                                       |
| number_of_members   | PositiveIntegerField | default=0                                            |
| leader              | ForeignKey           | CustomUser, on_delete=models.CASCADE, related_name='teams_lead'                    |
| competition_id      | ForeignKey           | Competition, on_delete=models.CASCADE, related_name='competition_teams              |
| project_title       | CharField            | max_length=100                                        |
| project_description | TextField            | required=True, unique=True                            |
| accepted_status     | CharField            | max_length=50, choices=Status.choices, default=Status.PENDING               |
| total_points        | PositiveIntegerField | default=0                                             |
| booth_number        | PositiveIntegerField | null=True, blank=True                                 |

4. Member

| Field      | Type       | Rules                                                            |
|------------|------------|------------------------------------------------------------------|
| team       | ForeignKey | Team, on_delete=models.CASCADE, related_name='memberships'       |
| member     | ForeignKey | CustomUser, on_delete=models.CASCADE, related_name='memberships' |

5. Award

| Field          | Type       | Rules                                                            |
|----------------|------------|------------------------------------------------------------------|
| competition_id | ForeignKey | Competition, on_delete=models.CASCADE, related_name='awards'     |
| name           | CharField  | max_length=150                                                   |
| team_id        | ForeignKey | Team, on_delete=models.CASCADE, related_name='awards', null=True |

6. Criteria

| Field          | Type                 | Rules                                  |
|----------------|----------------------|----------------------------------------|
| criteria       | TextField            | required=True, unique=True             |
| max_rating     | PositiveIntegerField | required=True, unique=True             |
| competition_id | ForeignKey           | Competition, on_delete=models.CASCADE, related_name='competition_criteria'     | 

7. Evaluation

| Field       | Type                 | Rules                                          |
|-------------|----------------------|------------------------------------------------|
| criteria_id | ForeignKey           | Criteria, on_delete=models.SET_NULL, null=True, related_name='evaluations'           |
| team_id     | ForeignKey           | Team, on_delete=models.CASCADE, related_name='evaluations'           |
| judge_id    | ForeignKey           | get_user_model(), on_delete=models.CASCADE, related_name='evaluations'           |
| rating      | PositiveIntegerField | required=True, unique=True                     |



## User Stories
1. The user should be able to sign-up/sign-in
2. The user should be able to register as a participant
3. The user should be able to request to be a judge
4. The user should be able to request to be a competition admin
5. The competition admin should be able to create/read/update/delete a competition
6. The competition admin should be able to accept/reject a project idea
7. The competition admin should be able to assign a judge to team
8. The competition admin should be able to create the evaluation criteria for the competition
9. The competition admin should be able to register all the different awards according to their competition
10. The competition admin should be able to assign all the teams a booth number
11. The system should be able to calculate the total points for each team
12. The system should be able to create a report of all the teams and their total points in descending order
13. The competition admin should be able to assign the awards to the teams
14. The judge should be able to access their assigned project teams 
15. The judge should be able to evaluate/rate the team according to the criteria
16. A participant should be able to create a team in a competition
17. The team leader should be able to register their project in the competition
18. The team leader should be able to register the team members to the project via CPR
19. The team members should be able to read their project’s dashboard
20. The team leader should be able to read/update/delete their project
21. The admin should be able to access their dashboard
22. The competition admin should be able to access their dashboard
23. The judge should be able to access their dashboard
24. The participant should be able to access their dashboard
25. The admin should have access to the whole website



## Entity Relationships

![ERD](media/readme/Inno_Hub.drawio.png)