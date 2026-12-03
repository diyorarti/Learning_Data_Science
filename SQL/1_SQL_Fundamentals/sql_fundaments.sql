
-- SQL
"""
SQL (Structured Query Language) is a standard langauge to intract with relational databases
    store data
    retrieve data
    update data
    delete data
    manage database structure
""";

-- RDBMS 
"""
RDBMS (Relational Database Management System) is a software that stores data in tables (relations) and manage it efficiently.
Examples:
    MySQL
    PostgreSQL
    Oracle Database
    Microsoft SQL Server
    SQLite
""";


-- SQL data types
"""
Category	                Data types
Integer	                    SMALLINT, INTEGER, BIGINT
Exact decimal	            NUMERIC, DECIMAL
Floating-point	            REAL, DOUBLE PRECISION, FLOAT
Character	                CHAR, VARCHAR, TEXT
Boolean	                    BOOLEAN
Date and time	            DATE, TIME, TIMESTAMP, TIMESTAMPTZ, INTERVAL
Auto-incrementing	        SMALLSERIAL, SERIAL, BIGSERIAL
Binary	                    BYTEA, BIT, VARBIT
Unique identifiers	        UUID
Semi-structured	            JSON, JSONB, XML
Collections	                ARRAY
Enumerated	                ENUM
Range	                    INT4RANGE, NUMRANGE, DATERANGE, etc.
Network	                    INET, CIDR, MACADDR
Geometric	                POINT, LINE, BOX, POLYGON, etc.
Other specialized types	    MONEY, TSVECTOR, TSQUERY, composite types

""";


-- Coding order
SELECT
FROM 
JOIN 
WHERE 
GROUP BY 
HAVING 
ORDER BY 
LIMIT;


-- Execution order
FROM 
JOIN 
WHERE 
GROUP BY 
HAVING 
SELECT 
DISTINCT 
ORDER BY 
LIMIT;