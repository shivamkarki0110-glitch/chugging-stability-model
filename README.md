# Chugging stability model for liquid rocket engines

A Python implementation of the Wenzel-Szuch double time lag model, which predicts whether a rocket combustor will chug.

## What is chugging?
Chugging is a low-frequency combustion instability in liquid rocket engines. Most engines are prone to chugging, especially when the injector pressure drop is low, such as during start-up or throttling. It has to be studied in order to reduce the possibility of chugging, as this low-frequency instability could trigger high-frequency combustion instability.

Chugging is triggered by a time lag. This is the time between the moment the propellants are injected into the combustion chamber and the moment they burn. In between, they go through a series of processes: breaking up of the liquid, atomisation, evaporation, mixing, and then reaction and heat release.

This time delay is only of the order of milliseconds, but it can still trigger chugging. Say a batch of propellant is injected into the combustor. Combustion takes place, which increases the pressure inside the chamber. The higher pressure pushes back on the injector, so less propellant flows in. Due to the time delay, the effect of this reduced flow is only felt later, and the pressure drops. More propellant then flows in, and the pressure rises again. This leads to pressure fluctuations inside the chamber, which could ultimately affect the feed system of the engine. If the injector pressure drop is too small, these fluctuations grow instead of dying out.



## What the model does

The model takes in:
- Time delays for the oxidizer and the fuel, made up of the evaporation and mixing delays
- Injector stiffness, which is the injector pressure drop divided by the chamber pressure, for each propellant
- Engine conditions: the propellant flow rates, the characteristic velocity c* and how it changes with mixture ratio, and the gas residence time in the chamber

The model follows a small pressure disturbance around the loop: chamber pressure → injector flow → time delay → combustion → chamber pressure. It finds the frequency at which the disturbance reinforces itself, and how large it is when it returns.

If the disturbance comes back bigger than it started, it grows and the engine is predicted to chug. If it comes back smaller, it dies out and the engine is predicted to be stable.

## Validation

**Verification: Casiano's published example.** The model reproduces the stability map in Casiano's thesis (Fig. 7.7). Chugging begins at a LOX injector stiffness of about 0.156, compared with about 0.155 read from the published figure.

![Stability map for Casiano's example](stability_map.png)

**Validation: Heidmann's experiment.** I applied the model to a LOX/GH2 circular combustor tested by NASA. It correctly identified both operating points I tested. The model predicts that a LOX injector stiffness of 0.21-0.25 is needed for stability, depending on the assumed time lag. The experiment showed about 0.25.

![Stability limit for Heidmann's combustor](heidmann_stability.png)



## Limitations and assumptions

- Frequency is overpredicted. The model gives 224-295 Hz at the chugging point, compared with about 150 Hz measured.
- LOX manifold dynamics are not included.
- Time lags are estimates.
- Two oxidizer lags were tested at the chugging point: 1.70 ms from my M.Tech thesis, and 1.22 ms scaled from the stable point using Szuch's evaporation correlation. The LOX droplet size was not measured, so the scaling assumes it is the same at both points.
- Only two operating points were tested.
- Injector pressure drops were read from Heidmann's published graphs.
- Ideal c\* values were used.
- Hydrogen flow is treated as sensitive to chamber pressure.


## References

1. L. M. Wenzel and J. R. Szuch, "Analysis of Chugging in Liquid-Bipropellant Rocket Engines Using Propellants with Different Vaporization Rates", NASA TN D-3080, 1965.
2. Szuch, J.R., 1970. Digital computer program for analysis of chugging instabilities (Vol. 7026). National Aeronautics and Space Administration;[For sale for Federal Scientific and Technical Information, Springfield, Virginia 22151.
3. Heidmann, M.F., 1965. Oxygen-jet behavior during combustion instability in a two-dimensional combustor (No. NASA-TN-D-2725).
4. Casiano, M.J., 2010. Extensions to the time lag models for practical application to rocket engine stability design.