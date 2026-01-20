# Using Cloud Storage in Toto Microservices

This repo is an example of a Python Toto Microservice that uses Cloud Storage services, by using the `CloudStorage` interface provided by the `totoms` package.

You can look at the `dlg/example.py` file to see how to use the `CloudStorageFactory` to create a storage client for different hyperscalers (AWS S3, GCP GCS, etc.) and using it to upload, download, list, read and write files. 