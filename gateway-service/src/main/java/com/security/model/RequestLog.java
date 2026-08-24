package com.security.model;

public class RequestLog {
    private String method;
    private String uri;
    private String ipAddress;
    private long bodySize;
    private int responseStatus;
    private long durationMs;
    private long timestamp;

    public RequestLog(String method, String uri, String ipAddress, long bodySize, int responseStatus, long durationMs, long timestamp) {
        this.method = method;
        this.uri = uri;
        this.ipAddress = ipAddress;
        this.bodySize = bodySize;
        this.responseStatus = responseStatus;
        this.durationMs = durationMs;
        this.timestamp = timestamp;
    }

    public String getMethod() { return method; }
    public void setMethod(String method) { this.method = method; }
    
    public String getUri() { return uri; }
    public void setUri(String uri) { this.uri = uri; }
    
    public String getIpAddress() { return ipAddress; }
    public void setIpAddress(String ipAddress) { this.ipAddress = ipAddress; }
    
    public long getBodySize() { return bodySize; }
    public void setBodySize(long bodySize) { this.bodySize = bodySize; }
    
    public int getResponseStatus() { return responseStatus; }
    public void setResponseStatus(int responseStatus) { this.responseStatus = responseStatus; }
    
    public long getDurationMs() { return durationMs; }
    public void setDurationMs(long durationMs) { this.durationMs = durationMs; }
    
    public long getTimestamp() { return timestamp; }
    public void setTimestamp(long timestamp) { this.timestamp = timestamp; }
}
