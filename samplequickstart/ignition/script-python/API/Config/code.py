def ScanFilesystem():
	""" Send a request to scan filesystem
	"""
	
	httpClient = system.net.httpClient()
	
	headers = {
		"X-Ignition-API-Token": API.Common.APIKey
	}
	
	response = httpClient.post(
		url = API.Common.baseUrl + "/data/api/v1/scan/config",
		headers = headers
	)
	
	return response