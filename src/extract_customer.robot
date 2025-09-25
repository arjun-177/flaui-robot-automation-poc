*** Settings ***
Library    FlaUILibrary    screenshot_on_failure=False
Library    OperatingSystem
Library    Collections

*** Test Cases ***
Simple JSON Extractor
    Set Screenshot Directory    NONE
    Sleep    3s
    
    Create Directory    src/results
    &{customer_json}=    Create Dictionary
    
    # Progress (Field 2, no label)
    ${progress}=    Get Text From Textbox    (//Edit[@AutomationId="labelValue"])[2]
    Set To Dictionary    ${customer_json}    Progress    ${progress}
    
    # Dynamic loop - convert your existing logic to JSON
    FOR    ${i}    IN RANGE    3    26
        TRY
            ${value}=    Get Text From Textbox    (//Edit[@AutomationId="labelValue"])[${i}]
            
            TRY
                ${label}=    Get Text From Textbox    (//Edit[@AutomationId="labelLabel"])[${i-1}]
            EXCEPT
                ${label}=    Set Variable    ${EMPTY}
            END
            
            # ONLY skip the separator line you mentioned
            Continue For Loop If    '${value}' == '- - - - - - - - - -&edsp;'
            
            # Add to JSON (use Field_X if no label)
            ${json_key}=    Set Variable If    '${label}' == '${EMPTY}'    Field_${i}    ${label}
            Set To Dictionary    ${customer_json}    ${json_key}    ${value}
            
        EXCEPT
            Continue For Loop
        END
    END
    
    # Convert to JSON and save
    ${json_string}=    Evaluate    json.dumps($customer_json, indent=2, ensure_ascii=False)    json
    Create File    src/results/customer_data.json    ${json_string}
    
    Log    ✅ Simple JSON extraction completed!
