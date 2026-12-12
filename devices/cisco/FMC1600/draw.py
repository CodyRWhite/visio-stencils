#!/usr/bin/env python3
"""Cisco Secure Firewall Management Center 1600 - Front + Rear SVGs (mm). Shared code: ../fmc_lib.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fmc_lib
fmc_lib.main("FMC1600", {(0,0),(1,0)}, False)
