from totoms.model import Hyperscaler
from totoms.storage.AWS import S3Impl
from totoms.storage.CloudStorage import CloudStorage
from totoms.storage.GCP import GCSImpl

class CloudStorageFactory: 
    
    @staticmethod
    def create_storage(hyperscaler: Hyperscaler, bucket_name: str) -> CloudStorage:
        """Factory method to create a CloudStorage instance based on the hyperscaler."""
        
        if hyperscaler == "aws":
            return S3Impl(bucket_name)
        elif hyperscaler == "gcp":
            return GCSImpl(bucket_name)
        else:
            raise ValueError(f"Unsupported hyperscaler: {hyperscaler}")