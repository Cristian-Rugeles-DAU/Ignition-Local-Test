def createTheme(name, enabled, description = "", entrypoint = "index.css"):
	""" Send a request to the gateway API to create a new custom theme
	
	Parameters
	----------
	name: str
		Custom theme name
	
	enabled: bool
		Custom theme enable
	
	description: str, default = ""
		Custom theme description
	
	entrypoint: str, default = "index.css"
		Custom theme entrypoint filename
	
	Returns
	-------
	HttpResponse
		The request's response
		
	"""
	httpClient = system.net.httpClient()
	
	data = [{
		"name": name,
		"collection": "core",
		"enabled": enabled,
		"description": description,
		"config": {
			"entrypoint": entrypoint
		}
	}]
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.post(
		url = API.Common.baseUrl + "/data/api/v1/resources/com.inductiveautomation.perspective/themes",
		data = data,
		headers = headers
	)
	
	return response

def updateTheme(name, signature, enabled = None, description = None, entrypoint = None):
	""" Send a request to the gateway API to update a custom theme
	
	Parameters
	----------
	name: str
		Custom theme name
	
	signature: str
		Custom theme signature
	
	enabled: bool
		Custom theme enable
	
	description: str, default = ""
		Custom theme description
	
	entrypoint: str, default = "index.css"
		Custom theme entrypoint filename
	
	Returns
	-------
	HttpResponse
		The request's response
		
	"""
	httpClient = system.net.httpClient()
	
	data = [{
		"name": name,
		"collection": "core",
		"signature": signature
	}]
	
	if enabled is not None:
		data[0]["enabled"] = enabled
	
	if description is not None:
		data[0]["description"] = description
	
	if entrypoint is not None:
		data[0]["config"] = {"entrypoint": entrypoint}
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.put(
		url = API.Common.baseUrl + "/data/api/v1/resources/com.inductiveautomation.perspective/themes",
		data = data,
		headers = headers
	)
	
	return response

def deleteTheme(name, signature):
	""" Send a request to the gateway API to delete a custom theme
	
	name: str
		The custom theme name
	
	signature: str
		The custom theme last signature
	
	Returns
	-------
	HttpResponse
		The request's response
	"""
	httpClient = system.net.httpClient()
	
	params = {
		"confirm": True
	}
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.delete(
		url = API.Common.baseUrl + "/data/api/v1/resources/com.inductiveautomation.perspective/themes/" + name + "/" + signature,
		params = params,
		headers = headers
	)
	
	return response

def updateThemeDataFile(name, filename, signature, content, rename = None):
	""" Send a request to create/update a data file in a custom theme
	
	Parameters
	----------
	name: str
		Custom theme name
	
	filename: str
		Custom theme filename
	
	signature: str
		Custom theme last signature
	
	content: str
		Content for the file create or updated
	
	rename: str, default = None
		If True, rename the data file with the new name
	
	Returns
	-------
	HttpResponse
		The request's response
	"""
	httpClient = system.net.httpClient()
	data = content
	
	params = {
		"signature": signature
	}
	
	if rename is not None:
		params["rename"] = str(rename)
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.put(
		url = API.Common.baseUrl + "/data/api/v1/resources/datafile/com.inductiveautomation.perspective/themes/" + name + "/" + filename,
		params = params,
		data = data,
		headers = headers
	)
	
	return response

def deleteThemeDataFile(name, filename, signature):
	""" Send a request to the gateway API to delete a data file from a custom theme
	
	name: str
		The custom theme name
	
	filename: str
		The custom theme filename
	
	signature: str
		The custom theme last signature
	
	Returns
	-------
	HttpResponse
		The request's response
	"""
	httpClient = system.net.httpClient()
	
	params = {
		"signature": signature
	}
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.delete(
		url = API.Common.baseUrl + "/data/api/v1/resources/datafile/com.inductiveautomation.perspective/themes/" + name + "/" + filename,
		params = params,
		headers = headers
	)
	
	return response

def listThemesResources():
	""" Send a request to list every themes resources
	"""
	
	httpClient = system.net.httpClient()
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.get(
		url = API.Common.baseUrl + "/data/api/v1/resources/list/com.inductiveautomation.perspective/themes",
		headers = headers
	)
	
	return response

def GetThemesDataFile(name, filename):
	""" Send a request to list every themes resources
	"""
	
	httpClient = system.net.httpClient()
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.get(
		url = API.Common.baseUrl + "/data/api/v1/resources/datafile/com.inductiveautomation.perspective/themes/" + name + "/" + filename,
		headers = headers
	)
	
	return response