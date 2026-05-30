import boto3

def run_audit():
    try:
        # Inisialisasi AWS EC2 Client untuk region Singapore
        ec2 = boto3.client('ec2', region_name='ap-southeast-1')
        res = ec2.describe_instances()

        # Header output yang bersih dan terstruktur
        headers = [
            'Instance ID', 'Instance Name', 'Status', 'Instance Type', 
            'Private IP', 'AMI ID', 'OS Name / AMI Name', 'Platform Details'
        ]
        print('\t'.join(headers))

        # Iterasi mengambil data instance
        for r in res.get('Reservations', []):
            for i in r.get('Instances', []):
                # Mengambil Tag 'Name', default '-' jika tidak ada
                name = next((t['Value'] for t in i.get('Tags', []) if t['Key'] == 'Name'), '-')
                status = i.get('State', {}).get('Name', '-')
                instance_type = i.get('InstanceType', '-')
                private_ip = i.get('PrivateIpAddress', '-')
                ami_id = i.get('ImageId', '-')
                platform_details = i.get('PlatformDetails', '-')
                
                # Resolusi nama AMI secara dinamis dengan penanganan error (anti-crash)
                try:
                    img_info = ec2.describe_images(ImageIds=[ami_id])['Images']
                    ami_name = img_info[0].get('Name', img_info[0].get('Description', 'Custom/Private AMI'))
                except Exception:
                    ami_name = 'Custom/Private AMI'
                    
                # Cetak data dengan pemisah tab (\t) agar rapi
                print(f"{i['InstanceId']}\t{name}\t{status}\t{instance_type}\t{private_ip}\t{ami_id}\t{ami_name}\t{platform_details}")

    except Exception as e:
        print('Error:', e)

if __name__ == "__main__":
    run_audit()