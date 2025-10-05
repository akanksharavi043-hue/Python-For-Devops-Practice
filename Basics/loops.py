#Using loops

list_of_clouds=["aws" , "gcp" , "azure" , "alibaba" , "digitalocean" ]

print(list_of_clouds)

#adding element at the end
list_of_clouds.append("salesforce")  
#adding element at specific position
list_of_clouds.insert(1,"ibm")       

print(list_of_clouds)

#Iteration of a list
for cloud in list_of_clouds:
    print(cloud)