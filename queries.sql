SELECT Sex, COUNT(*), AVG(Survived) FROM mytable GROUP BY Sex
SELECT Pclass, COUNT(*), AVG(Survived) FROM mytable GROUP BY Pclass
SELECT Sex, Pclass, COUNT(*), AVG(Survived) FROM mytable GROUP BY Sex, Pclass
SELECT Name, Age FROM mytable WHERE Survived = 1 AND Age < (SELECT AVG(Age) FROM mytable WHERE Survived = 1)
SELECT COUNT(*) FROM mytable")
SELECT AVG(Age) FROM  mytable WHERE Survived = 1 
SELECT Name, Age FROM mytable WHERE Survived = 1 AND Age < (SELECT AVG(Age) FROM mytable WHERE Survived = 1) LIMIT 10
WITH avg_survivor_age AS (SELECT AVG(Age) AS avg_age FROM mytable WHERE Survived = 1) SELECT Name, Age FROM mytable, avg_survivor_age WHERE Survived = 1 AND Age < avg_age LIMIT 10
SELECT Name, Sex, Age, RANK() OVER (PARTITION BY Sex ORDER BY Age DESC) AS age_rank FROM mytable LIMIT 15
SELECT Name, Sex, Age, RANK() OVER (PARTITION BY Sex ORDER BY Age DESC) AS age_rank FROM mytable ORDER BY Sex, age_rank LIMIT 15")
