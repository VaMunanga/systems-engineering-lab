## WHAT I LEARNED 
- A succesful sql statemnet is not necessarily a commited sql statemnt
- without begin each sql statemnt is actually considered as its own separate transaction
- transactions are important in actually noting and ensuring that alll database records and necessary operations within our system are executed properly following ACID properties we wouldnt want to commit one thing when a part of the process fails.
- There are operations that should fail or succeed altogether.
- a committed insert is an insertion whose enclosing transaction has successfully committed, regardless of how many operations that transaction contains.
- rolling back undoes uncommitted changes, not previously committed data.
- A databse driver enables python to communicate with postgresql
- A connection in simple terms is simply a representation of a communiation session with postgresql
- cursor- allows us to execute sql statements and retrieve results 
- Transaction -- groups databse operations into on elogical unit of work 
# INVERSION PRINCIPLE ON THE CONCEPTS 
# HOW COULD A PYTHON DATABASE ACCESS FAIL ?
1. Incorrect password 
2. PostgreSQL is not running 
3. SQL contains syntax errors
4. Forgetting to commit insertions
5. Forgetting to close connections 
6. Construct sql using f strubgs 
