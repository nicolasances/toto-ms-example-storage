
from fastapi import Request
from totoms.TotoDelegateDecorator import toto_delegate
from totoms.model import ExecutionContext, UserContext
from totoms.storage.CloudStorageFactory import CloudStorageFactory


@toto_delegate
async def say_hello(request: Request, user_context: UserContext, exec_context: ExecutionContext): 

    # Try to upload a file to bucket 
    bucket_name = 'totoexperiments-tome-bucket'
    
    # Create a local temp file
    local_file_path = './hello.txt'
    
    with open(local_file_path, 'w') as f:
        f.write('Hello, Toto Tome!')
        
    # Store it on S3 
    destination_path = 'todel/hello.txt'
    
    CloudStorageFactory.create_storage(exec_context.environment.hyperscaler, bucket_name);
    
    
    
    
    