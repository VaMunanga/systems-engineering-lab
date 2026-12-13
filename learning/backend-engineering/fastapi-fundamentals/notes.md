## WRITING MY OWN LOGS IN MY CODEBASE 
- this is a good practice to allow easy navigation of actual errors and also even debugging and all
-python is so good enough that it has its own logging module and thats amazing i actually thought i would be busy doing print statements and all so yeah happy we are 
- procedure in using TestClient - what we do is that we are working towards testing our endpoints at a higher level thus we can no longer do it manually thus we use TestClient which lets us tests our endpoints offline and less manually --BUT HOW? 

PROCEDURE: 
Import TestClient
Create a TestClient by passing FastAPI app to it
Create functions with a test_ prefix - STANDARD CONVENTION
Use the TestClient object as you would with httpx
Use simple assert statements in python for testing and all 

## SEPARATING TESTS
 - in the main.py you will be having your FastAPI app 
 - then in the same directory as teh one with the main.py file you then want to put in your test_main.py there to utilize the __init__.py in there 
 - thus you can use relative imports of objects and other stuff necessary for your tests in the test_main since its in the same directory 
 - You can always serach on google how to actually do the necessary httpx notes for maybe in the case that you need the client to pass information in the request abd yu dont know how to or even how to do it with requests - because HTTPX design is based on the requests design 
 
