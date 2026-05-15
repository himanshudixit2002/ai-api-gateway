package com.security.utils;

public class ValidationUtils {


    public static boolean isValid0(String input) {
        if (input == null) return false;
        return input.length() > 0;
    }
}
