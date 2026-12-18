(sec:instrument_modes)=
# Instrument Modes and Configurations
The following table lists the instrument modes for METIS {cite}`METIS-operational_concept`. All of these modes will be supported by the data reduction pipeline, where horizontal lines delimit groups of modes that can be reduced with the same set of recipes. Recipes for post-calibration processing may be available for individual modes within a group (e.g. {ac}`ADI` post-processing for HCI modes, Section {ref}`ssec:ADI_postprocessing`).

Exposures or sequences of exposures can be taken in pupil-tracking mode or in field-tracking mode. In the first case, the derotator keeps the pupil fixed with respect to the detector pixel rows and columns, while the field rotates. In the second case, the field is kept fixed, while the pupil rotates. For the pipeline, this has consequences when it comes to combining several exposures. In pupil-tracking mode, images have to be rotated in software before they can be stacked to improve signal to noise in scientific data products.

(tab:instrument_mode)=

<table>
<caption>The five main observing modes of METIS. The acronyms stand for: <strong>CVC</strong> – Classical Vortex Coronagraph; <strong>RAVC</strong> – Ring-apodized Vortex Coronagraph; <strong>APP</strong> – Apodized Phase Plate; N/A – not applicable.; <strong>P/T</strong> – pupil tracking; <strong>F/T</strong> – field tracking.</caption>
<tbody>
<tr>
<td rowspan="2" style="text-align: left;"><strong>Observing Mode</strong></td>
<td colspan="6" style="text-align: center;"><strong>Instrument Configuration</strong></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;"><strong>Subsystem</strong></td>
<td style="text-align: center;"><strong>Band</strong></td>
<td style="text-align: left;"><strong>IFS Setting</strong></td>
<td style="text-align: center;"><strong>HCI Mask</strong></td>
<td style="text-align: center;"><strong>P/T</strong></td>
<td style="text-align: center;"><strong>F/T</strong></td>
<td style="text-align: left;"><strong>Code [INS.mode]</strong></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><strong>Direct Imaging</strong></td>
<td style="text-align: center;">IMG</td>
<td style="text-align: center;">L, M</td>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: left;">IMG_LM</td>
</tr>
<tr>
<td style="text-align: center;">IMG</td>
<td style="text-align: center;">N</td>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: left;">IMG_N</td>
</tr>
<tr>
<td rowspan="3" style="text-align: left;"><strong>High Contrast Imaging</strong></td>
<td rowspan="2" style="text-align: center;">IMG</td>
<td rowspan="2" style="text-align: center;">L, M</td>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;">RAVC/CVC</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IMG_LM_(RA/C)VC</td>
</tr>
<tr>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;">APP</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IMG_LM_APP</td>
</tr>
<tr>
<td style="text-align: center;">IMG</td>
<td style="text-align: center;">N</td>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;">CVC</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IMG_N_CVC</td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><strong>Longslit spectroscopy</strong></td>
<td style="text-align: center;">IMG</td>
<td style="text-align: center;">L, M</td>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: left;">SPEC_LM</td>
</tr>
<tr>
<td style="text-align: center;">IMG</td>
<td style="text-align: center;">N</td>
<td style="text-align: left;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: left;">SPEC_N_LOW</td>
</tr>
<tr>
<td rowspan="4" style="text-align: left;"><strong>IFU spectroscopy</strong></td>
<td style="text-align: center;">IFU</td>
<td style="text-align: center;">L, M</td>
<td style="text-align: left;">full IFU field</td>
<td style="text-align: center;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: left;">IFU_nominal</td>
</tr>
<tr>
<td style="text-align: center;">IFU</td>
<td style="text-align: center;">L, M</td>
<td style="text-align: left;">extended <span class="math inline"><em>Δ</em><em>λ</em> = 300 nm</span></td>
<td style="text-align: center;"><span style="color: black!35">N/A</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: left;">IFU_extended</td>
</tr>
<tr>
<td rowspan="2" style="text-align: center;">IFU</td>
<td rowspan="2" style="text-align: center;">L, M</td>
<td rowspan="2" style="text-align: left;">full IFU field</td>
<td style="text-align: center;">APP</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IFU_nominal_APP</td>
</tr>
<tr>
<td style="text-align: center;">RAVC/CVC</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IFU_nominal_(RA/C)VC</td>
</tr>
<tr>
<td style="text-align: left;"><span>2-8</span></td>
<td rowspan="2" style="text-align: center;">IFU</td>
<td rowspan="2" style="text-align: center;">L, M</td>
<td rowspan="2" style="text-align: left;">extended <span class="math inline"><em>Δ</em><em>λ</em> = 300 nm</span></td>
<td style="text-align: center;">APP</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IFU_extended_APP</td>
</tr>
<tr>
<td style="text-align: left;"><span>5-8</span></td>
<td style="text-align: center;">RAVC/CVC</td>
<td style="text-align: center;"><span class="math inline">•</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;">IFU_extended_(RA/C)VC</td>
</tr>
</tbody>
</table>
