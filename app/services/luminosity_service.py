from app.models.schemas import LuminosityResult

def process_luminosity(elec_current:int , threshold: int = 1200 ) -> LuminosityResult:
    return LuminosityResult (    
        current_value = elec_current ,
        threshold = threshold ,
        is_dark = elec_current <  threshold
        
    )
    
    