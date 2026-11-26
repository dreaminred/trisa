from pathlib import Path

from read_cnf import read_cnf_file
from src.spectrum import Spectrum

def load_from_cnf(file_path: Path) -> Spectrum:

    raw_data = read_cnf_file(str(file_path.resolve()))

    return Spectrum()

def extract_data(cnf_file):
    # Read the .cnf file and extract the data
    data = read_cnf_file(cnf_file)

    # Metadata
    metadata_attributes = ['Energy coefficients',
                           'Energy unit',
                           'MCA type',
                           'Data source',
                           'Real time',
                           'Live time',
                           'Start time',
                           'Shape coefficients',
                           'Sample name',
                           'Sample id',
                           'Sample type',
                           'Sample units',
                           'Sample geometry',
                           'User name',
                           'Sample description',
                           'Number of channels',
                           'Total counts',
                           'Channels',
                           'Measurement mode'
                           ]

    spec_attributes = ['Energy', 'Channels data']

    ndarray_attributes = ['Energy', 
                          'Channels data', 'Energy coefficients', 'Shape coefficients', 'Channels']

    int_attributes = ['Number of channels', 'Total counts']

    # Grab the metadata and spectrum data from the extracted data
    metadata = {attr: data[attr] for attr in metadata_attributes if attr in data}
    spectrum_data = {attr: data[attr] for attr in spec_attributes if attr in data}
    # Append the filename to the metadata dictionary
    metadata['Filename'] = cnf_file
    # Convert ndarrays to lists for JSON serialization
    for attr in ndarray_attributes:
        if attr in metadata:
            metadata[attr] = metadata[attr].tolist()
        if attr in spectrum_data:
            spectrum_data[attr] = spectrum_data[attr].tolist()
    # Convert integers to regular Python types
    for attr in int_attributes:
        if attr in metadata:
            metadata[attr] = int(metadata[attr])
        if attr in spectrum_data:
            spectrum_data[attr] = int(spectrum_data[attr])
    # Combine the metadata and spectrum data into a single dictionary
    combined_data = {**metadata, **spectrum_data}
    return combined_data