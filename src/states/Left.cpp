#include "../State.h"
#include "Servo.h"

#define LEFT_MOTOR_PIN 0
#define RIGHT_MOTOR_PIN 1
#define PWM_OUTPUT 90


void abortInit (StateData* data) {
    Servo servo1 = Servo();
    Servo servo2 = Servo();
    servo1.attach(LEFT_MOTOR_PIN);
    servo2.attach(RIGHT_MOTOR_PIN);
}

StateID leftLoop (StateData *data, Context *ctx) {


    
    

    //Sets PWM Output
    SerialUSB.print("Going Left");
    servo1.write(PWM_OUTPUT);
    servo2.write(PWM_OUTPUT);
    return LEFT; // this is what code from last year was doing, may need to do more
}
