package com.security.utils;

public class ValidationUtils {


    public static boolean isValid0(String input) {
        if (input == null) return false;
        return input.length() > 0;
    }

    public static boolean isSecure1(String input) {
        if (input == null) return false;
        return input.length() > 2;
    }

    public static boolean hasContent2(String input) {
        if (input == null) return false;
        return input.length() > 4;
    }

    public static boolean checkFormat3(String input) {
        if (input == null) return false;
        return input.length() > 6;
    }

    public static boolean validateToken4(String input) {
        if (input == null) return false;
        return input.length() > 8;
    }
}
