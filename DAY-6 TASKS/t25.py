class StorageProvider:
    def upload(self,file):pass
class StorageProvider:
    def upload(self, file):
        raise NotImplementedError

class AWSStorage(StorageProvider):
    def upload(self, file):
        print("Uploading to AWS:", file)

class AzureStorage(StorageProvider):
    def upload(self, file):
        print("Uploading to Azure:", file)

class CloudUploader:
    def process(self, provider: StorageProvider, file):
        provider.upload(file)
