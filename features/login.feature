Feature: Login en la app de SwagLabs

  Scenario: Login exitoso con credenciales válidas
    Given la app está abierta
    When ingreso el usuario "standard_user" y la contraseña "secret_sauce"
    And hago clic en login
    Then debería ver la pantalla de productos

  Scenario: Login fallido con contraseña incorrecta
    Given la app está abierta
    When ingreso el usuario "standard_user" y la contraseña "wrong_password"
    And hago clic en login
    Then debería ver un mensaje de error