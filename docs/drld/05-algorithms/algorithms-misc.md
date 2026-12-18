(ssec:miscellanea)=
# Miscellanea
(sssec:gain)=
## Gain
The variance $N_{c}^{2}$ is related to the signal $S_{c}$ via {cite}`McLean2008`:

$$
N_{c}^{2} = \frac{1}{g} S_{c} + R_{c}^{2},
$$ (eq:signal-variance)

where $g$ is the gain and $R_{c}$ the readout noise. All quantities with subscript $c$ are in counts (ADU).

(ssec:vacair)=
## Conversion of wavelengths between vacuum and air regime
Since METIS measures spectral lines inside a vacuum cryostat, it only makes sense that the DRL will use vacuum wavelengths throughout, both for long-slit and IFU spectroscopy. The line lists are an external input to the pipeline, and if needed the wavelengths can be transformed as follows.

For the conversion of $\lambda_\textrm{vac}$ to $\lambda_\textrm{air}$ the {ac}`IAU` standard formula provided by Donald Morton {cite}`mor00` $\lambda_\textrm{air}=\lambda_\textrm{vac}/n$ is used, where



$$
\begin{align}
    s &=10^4 / \lambda_{\textrm{vac}}\\
    n &= 1+0.0000834254 + \frac{0.02406147}{(130 - s^2)} + \frac{0.00015998}{(38.9 - s^2)} \end{align}
$$ (eq:air2vacB)


The reverse transform $\lambda_\textrm{air}$ to $\lambda_\textrm{vac}$ was derived by N. Piskunov[^1], being $\lambda_\textrm{vac}=\lambda_\textrm{air}*n$ with



$$
\begin{align}
    s&=10^4 / \lambda_{\textrm{air}}\\
    n&=1 + 0.000083366242 + \frac{0.0240892687}{(130.106592452 - s^2)} + \frac{0.00015997409}{(38.925687933 - s^2)} \end{align}
$$ (eq:vac2air)


[^1]: <https://www.astro.uu.se/valdwiki/Air-to-vacuum%20conversion>
