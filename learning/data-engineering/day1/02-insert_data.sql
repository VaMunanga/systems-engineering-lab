INSERT INTO vendors(name , phone_number,is_active)
VALUES('Tina', '+263000000001',True),
    ('Miles', '+263000000002',True),
    ('Mue', '+263000000003',False)
RETURNING vendor_id;

INSERT INTO campuses(campus_id,name,location)
VALUES(1, 'HIT','Harare'),
    (2, 'UZ', 'Harare'),
    (3, 'NUST', 'Bulawayo')
RETURNING campus_id;

INSERT INTO products(name, price_cents,is_available)
VALUES('Rice and Chicken',150, True),
    ('Rice and Chicken Stew',150, True),
    ('Sadza and Chicken',150, True),
    ('Sadza and Chicken Stew',150, False)
RETURNING product_id;

