package com.master.devops;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
public class CalculatorController {

    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of("status", "ok", "version", "1.0.0");
    }

    @GetMapping("/sumar/{a}/{b}")
    public Map<String, Integer> sumar(@PathVariable int a, @PathVariable int b) {
        return Map.of("a", a, "b", b, "resultado", a + b);
    }
}
