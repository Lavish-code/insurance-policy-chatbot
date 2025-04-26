import os
from fpdf import FPDF
import tempfile

class InsuranceDocumentGenerator:
    def __init__(self):
        self.temp_dir = tempfile.mkdtemp()
    
    def generate_health_insurance_document(self):
        """Generate a sample health insurance policy document"""
        pdf = FPDF()
        pdf.add_page()
        
        # Title
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "Health Insurance Policy", ln=True, align="C")
        pdf.ln(5)
        
        # Introduction
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Introduction", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "This health insurance policy provides coverage for medical expenses including hospitalization, "
            "doctor visits, medications, and preventive care. This document outlines the coverage, limitations, "
            "exclusions, and procedures for filing claims.")
        pdf.ln(5)
        
        # Coverage Options
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Coverage Options", ln=True)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Basic Plan", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Annual deductible: $2,000 individual / $4,000 family\n"
            "- Co-insurance: 30% after deductible\n"
            "- Out-of-pocket maximum: $6,000 individual / $12,000 family\n"
            "- Primary care visit: $30 co-pay\n"
            "- Specialist visit: $60 co-pay\n"
            "- Emergency room: $300 co-pay (waived if admitted)\n"
            "- Prescription drugs: $15/$40/$75 for Tier 1/2/3")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Standard Plan", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Annual deductible: $1,000 individual / $2,000 family\n"
            "- Co-insurance: 20% after deductible\n"
            "- Out-of-pocket maximum: $4,000 individual / $8,000 family\n"
            "- Primary care visit: $20 co-pay\n"
            "- Specialist visit: $40 co-pay\n"
            "- Emergency room: $200 co-pay (waived if admitted)\n"
            "- Prescription drugs: $10/$30/$50 for Tier 1/2/3")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Premium Plan", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Annual deductible: $500 individual / $1,000 family\n"
            "- Co-insurance: 10% after deductible\n"
            "- Out-of-pocket maximum: $2,000 individual / $4,000 family\n"
            "- Primary care visit: $10 co-pay\n"
            "- Specialist visit: $20 co-pay\n"
            "- Emergency room: $100 co-pay (waived if admitted)\n"
            "- Prescription drugs: $5/$15/$30 for Tier 1/2/3")
        pdf.ln(5)
        
        # Claim Process
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Claim Process", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "1. Visit a healthcare provider within our network\n"
            "2. Present your insurance card at the time of service\n"
            "3. Pay any applicable co-pay or deductible\n"
            "4. The provider will submit the claim to us directly\n"
            "5. For out-of-network providers, submit claims through our online portal\n"
            "6. Include all required documentation (receipts, medical records)\n"
            "7. Claims are typically processed within 14 business days\n"
            "8. Reimbursement is issued for covered expenses")
        
        # Save the PDF
        filepath = os.path.join(self.temp_dir, "health_insurance_policy.pdf")
        pdf.output(filepath)
        return filepath
    
    def generate_auto_insurance_document(self):
        """Generate a sample auto insurance policy document"""
        pdf = FPDF()
        pdf.add_page()
        
        # Title
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "Auto Insurance Policy", ln=True, align="C")
        pdf.ln(5)
        
        # Introduction
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Introduction", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "This auto insurance policy provides protection against financial loss in the event of an accident or "
            "theft of your vehicle. This document outlines the coverage options, limitations, exclusions, and "
            "procedures for filing claims.")
        pdf.ln(5)
        
        # Coverage Options
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Coverage Options", ln=True)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Liability Coverage", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Bodily Injury Liability: $50,000 per person / $100,000 per accident\n"
            "- Property Damage Liability: $50,000 per accident\n"
            "- Covers damage and injuries you cause to others in an accident\n"
            "- Covers legal fees if you are sued as a result of an accident")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Collision Coverage", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Covers damage to your vehicle from an accident\n"
            "- Deductible options: $250, $500, or $1,000\n"
            "- Applies regardless of who is at fault\n"
            "- Required if your vehicle is financed or leased")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Comprehensive Coverage", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Covers non-accident damage (theft, vandalism, natural disasters)\n"
            "- Deductible options: $250, $500, or $1,000\n"
            "- Includes glass coverage\n"
            "- Required if your vehicle is financed or leased")
        pdf.ln(5)
        
        # Claim Process
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Claim Process", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "1. Report the accident to the police if necessary\n"
            "2. Contact our claims department within 24 hours\n"
            "3. Provide all requested documentation, including photos of damage\n"
            "4. Schedule an inspection with an adjuster\n"
            "5. Obtain repair estimates from approved repair shops\n"
            "6. Receive claim settlement after approval\n"
            "7. Choose whether to repair the vehicle or receive a payout")
        
        # Save the PDF
        filepath = os.path.join(self.temp_dir, "auto_insurance_policy.pdf")
        pdf.output(filepath)
        return filepath
    
    def generate_home_insurance_document(self):
        """Generate a sample home insurance policy document"""
        pdf = FPDF()
        pdf.add_page()
        
        # Title
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "Home Insurance Policy", ln=True, align="C")
        pdf.ln(5)
        
        # Introduction
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Introduction", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "This home insurance policy protects your home and belongings against damage or loss due to covered "
            "perils such as fire, theft, vandalism, and certain natural disasters. We also provide liability "
            "coverage for accidents that occur on your property.")
        pdf.ln(5)
        
        # Coverage Options
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Coverage Options", ln=True)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Dwelling Coverage", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Covers the structure of your home\n"
            "- Protection against fire, lightning, windstorm, hail, explosion\n"
            "- Coverage for attached structures (garage, deck)\n"
            "- Typically covers the full replacement cost of your home")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Personal Property Coverage", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Covers your belongings inside the home\n"
            "- Protection against theft, fire, and other covered perils\n"
            "- Typically 50-70% of dwelling coverage amount\n"
            "- Special limits for valuable items (jewelry, electronics)")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Liability Coverage", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Covers bodily injury or property damage to others\n"
            "- Legal defense costs if you are sued\n"
            "- Standard coverage: $100,000 to $500,000\n"
            "- Additional umbrella policies available")
        pdf.ln(5)
        
        # Claim Process
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Claim Process", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "1. Document the damage with photos and videos\n"
            "2. Contact our claims department immediately\n"
            "3. Complete the claim form on our website or mobile app\n"
            "4. Meet with an adjuster for damage assessment\n"
            "5. Provide inventory of damaged items if applicable\n"
            "6. Receive claim settlement after approval\n"
            "7. Work with approved contractors for repairs")
        
        # Save the PDF
        filepath = os.path.join(self.temp_dir, "home_insurance_policy.pdf")
        pdf.output(filepath)
        return filepath
    
    def generate_life_insurance_document(self):
        """Generate a sample life insurance policy document"""
        pdf = FPDF()
        pdf.add_page()
        
        # Title
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "Life Insurance Policy", ln=True, align="C")
        pdf.ln(5)
        
        # Introduction
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Introduction", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "This life insurance policy provides financial protection to your beneficiaries in the event of your "
            "death. We offer term life and whole life policies to meet different needs and financial situations.")
        pdf.ln(5)
        
        # Coverage Options
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Coverage Options", ln=True)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Term Life Insurance", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Provides coverage for a specific period (10, 20, or 30 years)\n"
            "- Fixed premiums for the term period\n"
            "- No cash value component\n"
            "- Higher death benefit for lower premiums\n"
            "- Convertible to permanent insurance")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Whole Life Insurance", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Provides lifetime coverage\n"
            "- Fixed premiums that never increase\n"
            "- Builds cash value over time\n"
            "- Allows for policy loans and withdrawals\n"
            "- May pay dividends (not guaranteed)")
        pdf.ln(5)
        
        pdf.set_font("Arial", "B", 10)
        pdf.cell(0, 5, "Universal Life Insurance", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "- Flexible premiums and death benefits\n"
            "- Builds cash value based on current interest rates\n"
            "- Option to change coverage amounts\n"
            "- Allows for policy loans and withdrawals\n"
            "- More flexibility than whole life")
        pdf.ln(5)
        
        # Claim Process
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Claim Process", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, 
            "1. Beneficiary must notify us of the policyholder's death\n"
            "2. Submit a certified death certificate and completed claim form\n"
            "3. Provide any additional requested documentation\n"
            "4. Choose payment method for the death benefit\n"
            "5. Receive payment after claim approval\n"
            "6. Typical processing time: 7-14 business days")
        
        # Save the PDF
        filepath = os.path.join(self.temp_dir, "life_insurance_policy.pdf")
        pdf.output(filepath)
        return filepath
    
    def generate_all_documents(self):
        """Generate all sample insurance documents"""
        files = []
        files.append(self.generate_health_insurance_document())
        files.append(self.generate_auto_insurance_document())
        files.append(self.generate_home_insurance_document())
        files.append(self.generate_life_insurance_document())
        return files

# Usage example:
# generator = InsuranceDocumentGenerator()
# document_files = generator.generate_all_documents()
# print(f"Generated documents at: {document_files}")