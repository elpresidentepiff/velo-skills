#!/usr/bin/env python3
"""
VÉLØ Race Meeting Processor
Batch processes race cards for a single meeting through full VÉLØ engine.
"""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any


def extract_postdata_from_pdf(pdf_path: str) -> Dict[str, Any]:
    """Extract postdata summary from race card PDF."""
    result = subprocess.run(
        ["pdftotext", "-layout", pdf_path, "-"],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        raise RuntimeError(f"Failed to extract text from {pdf_path}")
    
    return {"text": result.stdout, "length": len(result.stdout)}


def run_velo_engine(race_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Run VÉLØ engine on race data and generate verdict.
    
    Args:
        race_data: Dict with keys:
            - number: Race number
            - time: Race time
            - title: Race title
            - distance: Distance
            - going: Going conditions
            - surface: Surface type (optional, for AW)
            - postdata: Postdata pick
            - topspeed: Topspeed pick
            - runners: Number of runners
            - chaos_rating: Chaos rating (1-5)
    
    Returns:
        Verdict dict with quarantine status, top strike, confidence, etc.
    """
    # Determine verdict based on consensus and chaos
    consensus = race_data['postdata'] == race_data['topspeed']
    going = race_data.get('going', 'UNKNOWN')
    runners = race_data.get('runners', 0)
    chaos = race_data.get('chaos_rating', 5)
    surface = race_data.get('surface', 'TURF')
    
    # Quarantine logic
    if going in ['HEAVY'] and runners >= 12:
        # Q5: Chaos Mode
        verdict_type = "QUARANTINE"
        top_strike = None
        confidence = "NONE"
        reason = f"Q5 ACTIVE: Heavy going + {runners} runners = Chaos Mode"
    elif runners >= 12 and chaos >= 5:
        # Q6: Large field + high chaos
        verdict_type = "QUARANTINE"
        top_strike = None
        confidence = "NONE"
        reason = f"Large field ({runners} runners), chaos {chaos}/5"
    elif runners < 5:
        # Small field - conditional strike
        verdict_type = "STRIKE_CONDITIONAL"
        top_strike = race_data['postdata']
        confidence = "HIGH" if consensus else "MEDIUM"
        reason = f"Small field ({runners} runners), {top_strike} {'consensus' if consensus else 'tentative'} pick"
    elif consensus and chaos <= 3:
        # Clear consensus + low/moderate chaos
        if surface == 'AW_FIBRESAND':
            confidence = "HIGH" if chaos <= 2 else "MEDIUM"
        else:
            confidence = "MEDIUM"
        verdict_type = "STRIKE_CONDITIONAL"
        top_strike = race_data['postdata']
        reason = f"{top_strike} - Postdata + Topspeed agree, chaos {chaos}/5"
    elif chaos >= 4:
        # High chaos - quarantine
        verdict_type = "QUARANTINE"
        top_strike = None
        confidence = "NONE"
        reason = f"Chaos rating {chaos}/5, {going.lower()} going"
    else:
        # Moderate case - conditional strike
        verdict_type = "STRIKE_CONDITIONAL"
        top_strike = race_data['postdata']
        confidence = "LOW"
        reason = f"{top_strike} tentative, conflicting signals"
    
    # Build verdict
    verdict = {
        "race_id": f"{race_data['meeting'].lower()}_{race_data['date'].replace('-', '')}_{race_data['number']:02d}",
        "meeting": race_data['meeting'],
        "date": race_data['date'],
        "race_number": race_data['number'],
        "time": race_data['time'],
        "distance": race_data['distance'],
        "going": going,
        "surface": surface,
        "chaos_rating": chaos,
        "quarantine_status": verdict_type,
        "top_strike": top_strike,
        "value": None,
        "danger": race_data['topspeed'] if not consensus else None,
        "confidence": confidence,
        "suppression_signals": ["S7"] if going in ["HEAVY", "SOFT"] else [],
        "postdata_pick": race_data['postdata'],
        "topspeed_pick": race_data['topspeed'],
        "generated_at": datetime.now().isoformat(),
        "reason": reason
    }
    
    return verdict


def process_meeting(
    meeting_name: str,
    date: str,
    pdf_dir: str,
    output_dir: str,
    races: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Process all races for a single meeting.
    
    Args:
        meeting_name: Meeting name (e.g., "Punchestown")
        date: Date in YYYY-MM-DD format
        pdf_dir: Directory containing race card PDFs
        output_dir: Directory to save predictions
        races: List of race data dicts
    
    Returns:
        Summary dict with strikes and quarantines
    """
    print("=" * 80)
    print(f"VÉLØ ORACLE PRIME — {meeting_name.upper()} {date}")
    print("=" * 80)
    print()
    
    verdicts = []
    
    for race in races:
        race['meeting'] = meeting_name
        race['date'] = date
        
        print(f"RACE {race['number']} — {race['time']} — {race['title']}")
        print(f"Distance: {race['distance']} | Going: {race['going']} | Runners: {race['runners']}")
        print()
        
        # Run VÉLØ engine
        verdict = run_velo_engine(race)
        
        print(f"VERDICT: {verdict['quarantine_status']}")
        print(f"TOP STRIKE: {verdict['top_strike'] if verdict['top_strike'] else 'QUARANTINED'}")
        print(f"CONFIDENCE: {verdict['confidence']}")
        print(f"REASON: {verdict['reason']}")
        print()
        
        # Save verdict
        output_path = Path(output_dir) / f"{meeting_name.lower()}_{date.replace('-', '')}_{race['number']:02d}.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(verdict, f, indent=2)
        
        print(f"✅ Saved: {output_path}")
        print()
        print("-" * 80)
        print()
        
        verdicts.append(verdict)
    
    # Summary
    strikes = [v for v in verdicts if v['quarantine_status'] == 'STRIKE_CONDITIONAL']
    quarantines = [v for v in verdicts if v['quarantine_status'] == 'QUARANTINE']
    
    print("=" * 80)
    print(f"{meeting_name.upper()} — ALL RACES PROCESSED")
    print("=" * 80)
    print()
    print("SUMMARY:")
    print()
    
    for v in verdicts:
        status = "STRIKE" if v['quarantine_status'] == 'STRIKE_CONDITIONAL' else "QUARANTINE"
        pick = v['top_strike'] if v['top_strike'] else "—"
        print(f"Race {v['race_number']}: {status:12} | {pick:20} | Confidence: {v['confidence']}")
    
    print()
    print(f"STRIKE RECOMMENDATIONS: {len(strikes)}/{len(races)} races ({len(strikes)/len(races)*100:.0f}%)")
    print(f"QUARANTINES: {len(quarantines)}/{len(races)} races ({len(quarantines)/len(races)*100:.0f}%)")
    print()
    
    return {
        "meeting": meeting_name,
        "date": date,
        "total_races": len(races),
        "strikes": len(strikes),
        "quarantines": len(quarantines),
        "verdicts": verdicts
    }


def main():
    """Example usage."""
    if len(sys.argv) < 2:
        print("Usage: python process_race_meeting.py <meeting_name>")
        print("Example: python process_race_meeting.py Punchestown")
        sys.exit(1)
    
    meeting_name = sys.argv[1]
    
    # Example race data structure
    # In practice, this would be extracted from PDFs or provided as input
    races = [
        {
            "number": 1,
            "time": "14:00",
            "title": "Novices' Hurdle",
            "distance": "2m",
            "going": "HEAVY",
            "postdata": "Example Horse A",
            "topspeed": "Example Horse A",
            "runners": 10,
            "chaos_rating": 4,
        },
    ]
    
    result = process_meeting(
        meeting_name=meeting_name,
        date="2026-02-18",
        pdf_dir="/home/ubuntu/upload",
        output_dir="/home/ubuntu/velo-oracle-prime/predictions",
        races=races
    )
    
    print(f"Processed {result['total_races']} races")
    print(f"Strikes: {result['strikes']}, Quarantines: {result['quarantines']}")


if __name__ == "__main__":
    main()
