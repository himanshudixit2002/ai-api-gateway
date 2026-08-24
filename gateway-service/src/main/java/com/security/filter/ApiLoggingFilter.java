package com.security.filter;

import com.security.model.RequestLog;
import com.security.service.KafkaProducerService;
import jakarta.servlet.Filter;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.ServletRequest;
import jakarta.servlet.ServletResponse;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.stereotype.Component;

import java.io.IOException;

@Component
public class ApiLoggingFilter implements Filter {

    private final KafkaProducerService kafkaProducerService;

    public ApiLoggingFilter(KafkaProducerService kafkaProducerService) {
        this.kafkaProducerService = kafkaProducerService;
    }

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain) throws IOException, ServletException {
        HttpServletRequest req = (HttpServletRequest) request;
        HttpServletResponse res = (HttpServletResponse) response;

        long startTime = System.currentTimeMillis();
        
        chain.doFilter(request, response);
        
        long durationMs = System.currentTimeMillis() - startTime;
        
        RequestLog log = new RequestLog(
                req.getMethod(),
                req.getRequestURI(),
                req.getRemoteAddr(),
                req.getContentLengthLong() > 0 ? req.getContentLengthLong() : 0,
                res.getStatus(),
                durationMs,
                System.currentTimeMillis()
        );

        kafkaProducerService.sendRequestLog(log);
    }
}
