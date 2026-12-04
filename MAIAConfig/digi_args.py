import os
from k4FWCore.parseArgs import parser
from Common.argutils import add_argument_once
from TrackerDigi.timing_presets import TIMING_PRESETS

def get_digi_args():
    # Overlay + digitiser time windows together, by name. An argument rather
    # than constants in the config files, so a condor job's windows are fixed
    # at submit time (configs/ is transferred when each job starts).
    parser.add_argument(
        "--timing",
        help="Tracker integration time windows, by name (see "
             "TrackerDigi/timing_presets.py)",
        choices=sorted(TIMING_PRESETS),
        default="nominal",
    )

    # Shared with reco_args; added once so the two can be combined in one job.
    add_argument_once(
        parser,
        "--DD4hepXMLFile",
        help="Compact detector description file",
        type=str,
        default=os.environ.get("k4geo_DIR", "")+"/MuColl/MAIA/compact/MAIA_v0/MAIA_v0.xml",
    )

    parser.add_argument(
        "--OverlayFullPathToMuPlus",
        help="Path to files for muplus BIB overlay",
        type=str,
        default="/ospool/uc-shared/project/futurecolliders/data/fmeloni/DataMuC_MAIA_v0/v9/BIB10TeV/sim_mp/",
    )

    parser.add_argument(
        "--OverlayFullPathToMuMinus",
        help="Path to files for muminus BIB overlay",
        type=str,
        default="/ospool/uc-shared/project/futurecolliders/data/fmeloni/DataMuC_MAIA_v0/v9/BIB10TeV/sim_mm/",
    )

    parser.add_argument(
        "--OverlayFullNumberBackground",
        help="Number of background files used for BIB overlay",
        type=int,
        default=1666, #Magic number for EU24 BIB
    )

    parser.add_argument(
        "--OverlayIPBackgroundFileNames",
        help="Path(s) to file(s) used for incoherent pairs overlay",
        type=str,
        nargs="+",
        default=["/path/to/pairs.edm4hep.root"],
    )

    parser.add_argument(
        "--doOverlayFull",
        help="Do BIB overlay",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--doOverlayIP",
        help="Do incoherent pairs overlay",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--doOverlayCalo",
        help="Overlay background hits into the calorimeter collections. Off by "
             "default because the tracker-only digi does not consume them.",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--doFilterDL",
        help="Do double-layer filtering",
        action="store_true",
        default=False,
    )

    # Realistic (charge-transport) tracker digitisation.
    parser.add_argument(
        "--doRealisticDigiVertex",
        help="Digitise the vertex detector with the realistic MuonCVXDDigitiser "
             "instead of the parametric DDPlanarDigi smearing",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--doRealisticDigiInner",
        help="Digitise the inner tracker with the realistic MuonCVXDDigitiser "
             "instead of the parametric DDPlanarDigi smearing",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--doRealisticDigiOuter",
        help="Digitise the outer tracker with the realistic MuonCVXDDigitiser "
             "instead of the parametric DDPlanarDigi smearing",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--storeFiredPixels",
        help="With the realistic tracker digitisation, also write the fired pixels of every hit "
             "(<prefix>Pixels) and the hit -> pixel links (<prefix>RawHitRelations)",
        action="store_true",
        default=False,
    )

    # Shared with reco_args (the merger reads the coned hits when enabled).
    add_argument_once(
        parser,
        "--doTrackerConing",
        help="Filter tracker hits into cones around the signal MC particles (BIB cleaning)",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--coneAroundStatus",
        help="MC generator statuses the tracker coning builds cones around "
             "(e.g. 1 2 22 for staus, which are not status 1)",
        type=int,
        nargs="+",
        default=[1],
    )

    parser.add_argument(
        "--doCaloConing",
        help="Filter calorimeter hits into cones around the signal MC particles "
             "before the BIB hit selection",
        action="store_true",
        default=False,
    )

    parser.add_argument(
        "--caloConeWidth",
        help="Half-opening angle [rad] of the calorimeter cones (used with "
             "--doCaloConing)",
        type=float,
        default=0.6,
    )

    parser.add_argument(
        "--RandSeed",
        help="Random seed for digitization",
        type=int,
        default=42,
    )

    return parser.parse_known_args()[0]
