-- SQL data types
"""
A data type defines what kind of value a column can store, how much storage it requires, 
and what operation can be performed on that value.             
    Integer:
        SMALLINT - storage:2 bytes  -  minimum value:-32,768  - maximum value:32,767
        INTEGER  - storage:4 bytes  -  minimum value:-2,147,483,648  - maximum value:2,147,483,647
        BIGINT   - storage:8 bytes  -  minimum value:-9.22 x 10¹⁸ approx  - maximum value:9.22 x 10¹⁸ approx.	

    Exact decimal:
        stores exact decimal values. 
        NUMERIC(precision, scale), DECIMAL(precision, scale)
        NUMERIC, 
        DECIMAL

    Floating-point:
        stores approximate numerical values
        REAL                 storage:4bytes  -  6 decimal digits
        DOUBLE PRECISION     storage:8bytes  -  15 decimal digits
        FLOAT                storage:4 or 8 bytes	Depends on binary precision

    Charactar
        stores text and strings
        CHAR, 
        VARCHAR, 
        TEXT

    Boolean
        BOOLEAN

    Date and time	         
        DATE, 
        TIME, 
        TIMESTAMP, 
        TIMESTAMPTZ, 
        INTERVAL

    Auto-incrementing	     
        SMALLSERIAL, 
        SERIAL, 
        BIGSERIAL

    Binary
        BYTEA, 
        BIT, 
        VARBIT

    Unique identifiers	    
        UUID

    Semi-structured	         
        JSON, 
        JSONB, 
        XML

    Collections
        ARRAY

    Enumerated	             
        ENUM

    Range
        INT4RANGE, 
        NUMRANGE, 
        DATERANGE

    Network
        INET, 
        CIDR, 
        MACADDR

    Geometric
        POINT, 
        LINE, 
        BOX, 
        POLYGON, etc.

    Other specialized types
        MONEY, 
        TSVECTOR, 
        TSQUERY, 
        composite types

""";