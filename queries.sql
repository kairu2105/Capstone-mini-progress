SELECT Sex, COUNT(*), AVG(Survived) FROM mytable GROUP BY Sex
SELECT Pclass, COUNT(*), AVG(Survived) FROM mytable GROUP BY Pclass
SELECT Sex, Pclass, COUNT(*), AVG(Survived) FROM mytable GROUP BY Sex, Pclass