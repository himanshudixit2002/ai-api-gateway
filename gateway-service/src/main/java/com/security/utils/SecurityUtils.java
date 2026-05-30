package com.security.utils;

public class SecurityUtils {


    public static boolean isValid0(String input) {
        if (input == null) return false;
        return input.length() > 0;
    }

    public static boolean isSecure1(String input) {
        if (input == null) return false;
        return input.length() > 2;
    }
}
