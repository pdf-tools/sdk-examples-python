"""
File: barcodes.py
Usage: python ./barcodes.py <input_path> <output_path> <barcodes_path>
Author: PDF Tools AG
Copyright: Copyright (C) 2024 PDF Tools AG, Switzerland

Extract barcodes from a PDF

"""

import io
from pdftools_sdk.pdf import Document
from pdftools_sdk.ocr import Engine, Processor, OcrOptions
from pdftools_sdk.ocr.barcode_handling import BarcodeHandling
from pdftools_sdk.ocr.page_processing_mode import PageProcessingMode

import argparse, io

def warning_handler(message: str, category, page_no: int, context: str):
    if page_no > 0:
        print(f"- {category.name}: {message} ({context} page {page_no})")
    else:
        print(f"- {category.name}: {message} ({context})")


def extract_barcodes(input_path: str, output_path: str, barcodes_path: str):
    # Create the barcode reader OCR engine
    with Engine.create('barcodes') as engine:
        # Open input document
        with io.FileIO(input_path, 'rb') as in_stream:
            with Document.open(in_stream) as input_document:
                # Configure OCR options for barcode extraction
                options = OcrOptions()
                # Configure barcode handling: extract detected barcodes as XML
                with io.FileIO(barcodes_path, 'wb+') as barcodes_stream:
                    options.barcode_options.mode = BarcodeHandling.EXTRACT
                    options.barcode_options.xml_output_stream = barcodes_stream
                    # Configure page OCR: process all non-empty pages so the barcode engine runs on each
                    options.page_options.mode = PageProcessingMode.ALL
                    # Create the OCR processor and add a warning handler
                    processor = Processor()
                    processor.add_warning_handler(warning_handler)
                    # Create stream for output PDF
                    with io.FileIO(output_path, 'wb+') as output_stream:
                        # Process the document: detect barcodes and write them to barcodes_path as XML
                        processor.process(input_document, engine, output_stream, options)



if __name__ == "__main__":
    # Create the parser
    parser = argparse.ArgumentParser(description="Detect barcodes in a PDF document and write them as XML. The processed PDF is written to the output path; the recognized barcodes (value, type, page, and bounding box) are written to a separate XML file.", usage="python ./barcodes.py <input_path> <output_path> <barcodes_path>")

    # Add arguments
    parser.add_argument("input_path", type=str)
    parser.add_argument("output_path", type=str)
    parser.add_argument("barcodes_path", type=str)

    # Parse the arguments
    args = parser.parse_args()

    input_path = args.input_path
    output_path = args.output_path
    barcodes_path = args.barcodes_path

    try:
        # By default, a test license key is active. In this case, a watermark is added to the output. 
        # If you have a license key, please uncomment the following call and set the license key.
        # from pdftools_sdk.sdk import Sdk
        # Sdk.initialize("<-- insert license key -->")

        extract_barcodes(input_path, output_path, barcodes_path)

        print(f"Successfully extracted barcodes to {barcodes_path}")

        exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        exit(1)