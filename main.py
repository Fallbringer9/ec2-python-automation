import boto3

ec2 = boto3.client("ec2")

response = ec2.describe_instances()

instances_found = 0

for reservation in response.get("Reservations", []):
    for instance in reservation.get("Instances", []):
        instances_found += 1

        instance_id = instance["InstanceId"]
        state = instance["State"]["Name"]
        instance_type = instance["InstanceType"]
        az = instance["Placement"]["AvailabilityZone"]
        public_ip = instance.get("PublicIpAddress", "N/A")

        name = "N/A"
        for tag in instance.get("Tags", []):
            if tag["Key"] == "Name":
                name = tag["Value"]

        print(f"{instance_id} | {name} | {instance_type} | {state} | {public_ip} | {az}")

if instances_found == 0:
    print("Aucune instance EC2 trouvée dans cette région.")