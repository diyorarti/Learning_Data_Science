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
            NUMERIC(precision, scale)
            DECIMAL(precision, scale)

    Floating-point:
        stores approximate numerical values
        REAL                 storage:4bytes             6 decimal digits
        DOUBLE PRECISION     storage:8bytes             15 decimal digits
        FLOAT                storage:4 or 8 bytes	    Depends on binary precision

    Charactar
        stores text and strings
            CHAR(n):       Fixed-length character string (n number characters)
            VARCHAR(n):    Variable-length string with a maximum lentg (n represents maximum number of characters)
            VARCHAR:       Variable-length string without a specified limit
            TEXT:          Variable-length string without a specified limit

    Boolean
        BOOLEAN

    Date and time:
        DATE            2026-12-03              stores only the calendar date
        TIME            10:30:45                stores only the time of a day without a date
        TIMESTAMP       2026-12-03 10:30:45     stores date and time together without timezone
        TIMESTAMPTZ     2026-12-03 10:30:45+01  stores date and time together with timezone
        INTERVAL        30 days                 stores a duration of time

    Auto-incrementing	
        these automatically generate integer values using sequences     
            SMALLSERIAL         SMALLINT        2 bytes
            SERIAL              INTEGER         4 bytes
            BIGSERIAL           BIGINT          8 bytes
        example usage
        "CREATE TABLE customers (
                customer_id SERIAL PRIMARY KEY,
                full_name VARCHAR(100)
            );
        "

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