#define F_CPU 16000000UL

#include <avr/io.h>
#include <util/delay.h>

/*
 * Water-level sensor analog output -> A0 / ADC0
 * Low, medium, high LEDs -> D2, D3, D4 (each through a resistor)
 * Buzzer -> D5
 */

#define LOW_THRESHOLD     300
#define MEDIUM_THRESHOLD  600
#define HIGH_THRESHOLD    800

#define LOW_LED     PD2
#define MEDIUM_LED  PD3
#define HIGH_LED    PD4
#define BUZZER      PD5

static void adc_init(void)
{
    // Use AVcc as the ADC reference; select ADC0 (A0).
    ADMUX = (1 << REFS0);

    // Enable ADC and set prescaler to 128 (16MHz/128 = 125kHz).
    ADCSRA = (1 << ADEN)
           | (1 << ADPS2)
           | (1 << ADPS1)
           | (1 << ADPS0);
}

static unsigned int adc_read(void)
{
    // Start conversion.
    ADCSRA |= (1 << ADSC);

    // Wait for conversion to finish.
    while (ADCSRA & (1 << ADSC))
    {
        // Wait
    }

    return ADC;
}

int main(void)
{
    // Set D2-D5 as outputs.
    DDRD |= (1 << LOW_LED)
          | (1 << MEDIUM_LED)
          | (1 << HIGH_LED)
          | (1 << BUZZER);

    adc_init();

    while (1)
    {
        unsigned int level = adc_read();

        // Turn off all indicators before setting the current level.
        PORTD &= ~((1 << LOW_LED)
                 | (1 << MEDIUM_LED)
                 | (1 << HIGH_LED)
                 | (1 << BUZZER));

        if (level >= HIGH_THRESHOLD)
        {
            // High level: High LED and Buzzer on
            PORTD |= (1 << HIGH_LED) | (1 << BUZZER);
        }
        else if (level >= MEDIUM_THRESHOLD)
        {
            // Medium level: Medium LED on
            PORTD |= (1 << MEDIUM_LED);
        }
        else if (level >= LOW_THRESHOLD)
        {
            // Low level: Low LED on
            PORTD |= (1 << LOW_LED);
        }

        _delay_ms(500);
    }

    return 0;
}