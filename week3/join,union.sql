create table projects(
id serial primary key,
name varchar(100),
description text,
deadline date
);


create table department(
id serial  primary key,
name varchar(100)
);

create table employees(
id serial  primary key,
first_name varchar(100),
last_name varchar(100),
salary decimal,
dep_id int,
foreign key (dep_id) references department(id)
);

create table users(
id uuid primary key default gen_random_uuid(),
user_name varchar(100)

)


-- Existing data
-- NOTE: DATA FOR THE 'JOIN' LECTURE 
INSERT INTO department (name) VALUES
('HR'),
('IT'),
('Finance'),
('Marketing'),
('Sales'),
('Operations'),
('Legal'),
('R&D');

INSERT INTO employees (first_name, last_name, salary, dep_id) VALUES
('Alice','Smith',52000,1),
('Bob','Johnson',68000,2),
('Charlie','Brown',75000,2),
('David','Miller',48000,1),
('Emma','Davis',82000,3),
('Frank','Wilson',91000,3),
('Grace','Taylor',61000,4),
('Henry','Anderson',73000,5),
('Ivy','Thomas',54000,6),
('Jack','Moore',66000,7),
('Karen','Martin',72000,8),
('Leo','Jackson',58000,4),
('Mia','White',64000,5),
('Noah','Harris',77000,6),
('Olivia','Clark',83000,2),
('Paul','Lewis',59000,1),
('Quinn','Walker',71000,3),
('Ryan','Hall',69000,4),
('Sophia','Allen',88000,8),
('Tom','Young',62000,7),
('Uma','King',56000,5),
('Victor','Wright',94000,3),
('Wendy','Scott',51000,1),
('Xavier','Green',87000,2),
('Yara','Adams',73000,6),
('Zane','Baker',67000,4),
('Aaron','Carter',60000,5),
('Bella','Evans',72000,2),
('Caleb','Turner',81000,3),
('Diana','Phillips',55000,1),
('Ethan','Campbell',79000,6),
('Fiona','Parker',66000,4),
('George','Collins',70000,7),
('Hannah','Edwards',85000,8),
('Isaac','Stewart',63000,2),
('Julia','Sanchez',76000,3),
('Kevin','Morris',68000,5),
('Lily','Rogers',72000,6),
('Marcus','Reed',90000,3),
('Nina','Cook',58000,4),
('Owen','Morgan',74000,2),
('Penny','Bell',52000,1),
('Ralph','Murphy',87000,8),
('Sara','Bailey',61000,7),
('Trent','Rivera',69000,5),
('Vera','Cooper',78000,6),
('Will','Richardson',83000,2),
('Zoe','Cox',71000,3); 


select e.first_name,e.last_name,d.name,e.salary 
from employees e
inner join department d
on d.id = e.dep_id;

select e.first_name,e.last_name,d.name,e.salary 
from employees e
left join department d
on d.id = e.dep_id;


select e.first_name,e.last_name,d.name,e.salary 
from employees e
right join department d
on d.id = e.dep_id;

select e.first_name,e.last_name,d.name,e.salary 
from employees e
full join department d
on d.id = e.dep_id;



create table g_students(
id serial primary key,
name varchar(100),
g_year int
);

create table students(
id serial primary key,
name varchar

);

insert into g_students (name,g_year) values
('ali',2020) , ('ahmed' , 2019);

insert into students (name) values
('ali') , ('ahmed');

select id,name,'G' as type from g_students
union 
select id,name,'s' as type from g_students

