# VehicleServiceCollectionSdk Python SDK 1.0.0<a id="vehicleservicecollectionsdk-python-sdk-100"></a>

Welcome to the VehicleServiceCollectionSdk SDK documentation. This guide will help you get started with integrating and using the VehicleServiceCollectionSdk SDK in your project.

## Versions<a id="versions"></a>

- SDK version: `1.0.0`

## About the API<a id="about-the-api"></a>

## Vehicle Service Collection<a id="vehicle-service-collection"></a>

This collection covers the core CRUD operations for the **Vehicle Service API**, allowing you to manage a fleet of vehicle records. Each vehicle is identified by a unique ID, and all requests and responses use JSON.

### Endpoints<a id="endpoints"></a>

| Method   | Endpoint        | Description                      |
| -------- | --------------- | -------------------------------- |
| `POST`   | `/vehicles`     | Create a new vehicle record      |
| `GET`    | `/vehicles`     | Retrieve a list of all vehicles  |
| `GET`    | `/vehicles/:id` | Retrieve a single vehicle by ID  |
| `PATCH`  | `/vehicles/:id` | Update an existing vehicle by ID |
| `DELETE` | `/vehicles/:id` | Delete a vehicle by ID           |

### Base URL<a id="base-url"></a>

All requests use the `{{baseUrl}}` environment variable as the base URL. Make sure the **Mock environment** is selected and that `baseUrl` is set before sending requests.

### Authentication<a id="authentication"></a>

This collection uses an **API Key** (`X-API-Key`) for authentication, configured at the collection level and inherited by all requests.

## Table of Contents<a id="table-of-contents"></a>

- [Setup & Configuration](#setup--configuration)
  - [Supported Language Versions](#supported-language-versions)
  - [Installation](#installation)
- [Authentication](#authentication)
  - [API Key Authentication](#api-key-authentication)
- [Setting a Custom Timeout](#setting-a-custom-timeout)
- [Sample Usage](#sample-usage)
- [Services](#services)
- [Models](#models)

# Setup & Configuration<a id="setup--configuration"></a>

## Supported Language Versions<a id="supported-language-versions"></a>

This SDK is compatible with the following versions: `Python >= 3.7`

## Installation<a id="installation"></a>

To get started with the SDK, we recommend installing using `pip`:

```bash
pip install vehicle_service_collection_sdk
```

If you are using Python 3, you can use `pip3` instead:

```bash
pip3 install vehicle_service_collection_sdk
```

## Authentication<a id="authentication"></a>

### API Key Authentication<a id="api-key-authentication"></a>

The VehicleServiceCollectionSdk API uses API keys as a form of authentication. An API key is a unique identifier used to authenticate a user, developer, or a program that is calling the API.

#### Setting the API key<a id="setting-the-api-key"></a>

When you initialize the SDK, you can set the API key as follows:

```py
VehicleServiceCollectionSdk(
    api_key="YOUR_API_KEY",
    timeout=10000
)
```

If you need to set or update the API key after initializing the SDK, you can use:

```py
sdk.set_api_key("YOUR_API_KEY")
```

## Setting a Custom Timeout<a id="setting-a-custom-timeout"></a>

You can set a custom timeout for the SDK's HTTP requests as follows:

```py
from vehicle_service_collection_sdk import VehicleServiceCollectionSdk

sdk = VehicleServiceCollectionSdk(timeout=10000)
```

# Sample Usage<a id="sample-usage"></a>

Below is a comprehensive example demonstrating how to authenticate and call a simple endpoint:

```py
from vehicle_service_collection_sdk import VehicleServiceCollectionSdk, Environment

sdk = VehicleServiceCollectionSdk(
    api_key="YOUR_API_KEY",
    base_url=Environment.DEFAULT.value,
    timeout=10000
)

result = sdk.vehicle_service_collection_sdk.get_all_vehicles()

print(result)

```

# Async Usage<a id="async-usage"></a>

The SDK includes an Async Client for making asynchronous API requests. This is useful for applications that need non-blocking operations, like web servers or apps with a graphical user interface.

```py
import asyncio
from vehicle_service_collection_sdk import VehicleServiceCollectionSdkAsync, Environment
from vehicle_service_collection_sdk.models import CreateAVehicleRequest

sdk = VehicleServiceCollectionSdkAsync(
    api_key="YOUR_API_KEY",
    base_url=Environment.DEFAULT.value,
    timeout=10000
)


request_body = CreateAVehicleRequest(
    nick_name="The Lisa Marie",
    vin="4M2DV11W4RDJ53322",
    make="Mercury",
    model="Villager",
    year="1994",
    miles=159864
)

async def main():
  result = await sdk.vehicle_service_collection_sdk.create_a_vehicle(request_body=request_body)
  print(result)

asyncio.run(main())
```

## Services<a id="services"></a>

The SDK provides various services to interact with the API.

<details> 
<summary>Below is a list of all available services:</summary>

| Name                           |
| :----------------------------- |
| vehicle_service_collection_sdk |

</details>

## Models<a id="models"></a>

The SDK includes several models that represent the data structures used in API requests and responses. These models help in organizing and managing the data efficiently.

<details> 
<summary>Below is a list of all available models:</summary>

| Name                  | Description |
| :-------------------- | :---------- |
| CreateAVehicleRequest |             |

</details>
