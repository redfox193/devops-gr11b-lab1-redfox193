CREATE TABLE teachers (
    id SERIAL PRIMARY KEY,
    leader_name VARCHAR(255) NOT NULL,
    club_name VARCHAR(255) NOT NULL,
    student_count INT NOT NULL DEFAULT 0
);

INSERT INTO teachers (leader_name, club_name, student_count) VALUES 
('Гончаров Сергей', 'Робототехника', 10),
('Игнатчик ульяана', 'Программирование', 8),
('Довгий Александр', 'Дизайн', 3),
('Шрубок Анна', 'Алгебра', 5);