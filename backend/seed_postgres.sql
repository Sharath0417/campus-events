-- seed_postgres.sql (run with: psql -U postgres -d campus_events -f backend/db/seed_postgres.sql)

INSERT INTO colleges (name, location) VALUES ('ABC College','City A');
INSERT INTO colleges (name, location) VALUES ('XYZ Institute','City B');

-- Insert students (adjust college ids if needed)
INSERT INTO students (name, email, college_id) VALUES ('Riya','riya@abc.edu',1);
INSERT INTO students (name, email, college_id) VALUES ('Amit','amit@abc.edu',1);
INSERT INTO students (name, email, college_id) VALUES ('Neha','neha@xyz.edu',2);
INSERT INTO students (name, email, college_id) VALUES ('Karan','karan@xyz.edu',2);

-- Insert events (use proper timestamp format)
INSERT INTO events (college_id, title, type, starts_at, ends_at, venue, capacity)
VALUES (1, 'AI Workshop', 'Workshop', now() + interval '3 days', now() + interval '3 days' + interval '3 hours', 'Main Auditorium', 120);

INSERT INTO events (college_id, title, type, starts_at, ends_at, venue, capacity)
VALUES (1, 'Tech Talk: Cloud', 'Seminar', now() + interval '7 days', now() + interval '7 days' + interval '2 hours', 'Conference Room', 80);

INSERT INTO events (college_id, title, type, starts_at, ends_at, venue, capacity)
VALUES (2, 'Coding Hackathon', 'Hackathon', now() + interval '10 days', now() + interval '11 days', 'Computer Lab', 200);
