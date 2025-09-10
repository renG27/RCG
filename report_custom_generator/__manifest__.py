# -*- coding: utf-8 -*-
{
    "name": "Custom Report Generator",
    "summary": "Houses all custom-generated PDF reports for the company.",
    "version": "16.0.1.0.0",
    "category": "Reporting",
    "author": "Your Name",
    "website": "https://www.yourcompany.com",
    "depends": [
        "purchase_stock",
        "purchase_request",
        "custom_make_for_shortfall",
    ],
    "data": [
        'data/sequence.xml',
        'report/purchase_report.xml',
        'report/purchase_template.xml',
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}