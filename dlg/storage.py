
from fastapi import Request
from totoms.TotoDelegateDecorator import toto_delegate
from totoms.model import ExecutionContext, UserContext
from totoms.storage.CloudStorageFactory import CloudStorageFactory
from totoms import ValidationError


@toto_delegate
async def test_storage(request: Request, user_context: UserContext, exec_context: ExecutionContext): 
    
    bucket_name = request.query_params.get("bucket", None)
    logger = exec_context.logger
    cid = exec_context.cid
    
    if not bucket_name: 
        raise ValidationError("Missing 'bucket' query parameter.")

    # Create a local temp file
    local_file_path = './hello.txt'
    
    with open(local_file_path, 'w') as f:
        f.write('Hello, Toto Tome!')
        
    # Store it on S3 
    destination_path = 'todel/hello.txt'
    
    storage = exec_context.get_storage(bucket_name)
    
    # Create the file
    storage.upload_file(local_file_path, destination_path)
    
    # List files
    files = storage.list_files('todel/')
    
    logger.log(cid, f"Files in bucket: {files}")
    
    # Get the file content
    content = storage.get_file_content(destination_path)
    logger.log(cid, f"File content: {content}")
    
    # Download the file back
    download_path = './downloaded_hello.txt'
    storage.download_file(destination_path, download_path)
    
    # Delete the file from storage
    storage.delete_file(destination_path)
    
    return {
        "uploaded_file": destination_path,
        "downloaded_file": download_path,
        "file_content": content,
        "files_in_bucket": files
    }
    