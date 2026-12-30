"""Excel と比較する検索の重複、集計範囲、端数、表示形式、省略引数の組合せ。"""

LOOKUPS = [
    "MATCH(2,{1;2;2;3})",
    "MATCH(2,{3;2;2;1},-1)",
    "MATCH(2,{1;2;2;3},0)",
    "MATCH(2.5,{1;2;2;3},1)",
    "MATCH(1.5,{3;2;2;1},-1)",
    "VLOOKUP(2,{1,100;2,150;2,180;3,200},2)",
    "VLOOKUP(2.5,{1,100;2,150;2,180;3,200},2)",
    "VLOOKUP(2,{1,100;2,150;2,180;3,200},2,FALSE)",
    "VLOOKUP(2,A1:B3,2,)",
    "VLOOKUP(2.5,A1:B3,2,)",
    'VLOOKUP("営*",C1:D3,2,FALSE)',
    'VLOOKUP("開発",C1:D3,2,FALSE)',
    "VLOOKUP(1,A1:D3,0,FALSE)",
    "MATCH(2.5,A1:A3,)",
    "MATCH(2.5,A1:A3)",
    "MATCH(2,A1:A3,0)",
    'MATCH("開*",C1:C3,0)',
    "INDEX(A1:B1,2)",
    "INDEX(A1:B1,,2)",
    "INDEX(A1:B3,2)",
    "INDEX(A1:B3,2,2)",
    "INDEX(A1:A3,2)",
    "INDEX(A1:A3,2,)",
    "INDEX(A1:B3,-1,1)",
    "INDEX(A1:B3,2,3)",
    "INDEX(A1:B3,4,2)",
    "INDEX(D1:D3,3)",
    "SUM(INDEX(B1:B3,0))",
    "SUM(INDEX(A1:B3,,2))",
    "SUM(INDEX(A1:B3,0,2))",
    "SUM(INDEX(A1:B3,2,0))",
]
CRITERIA = [
    'SUMIF(A1:A3,">1",B1)',
    'SUMIF(A1:A3,">1",B1:B2)',
    'SUMIF(A1:A2,">0",B1:B3)',
    'SUMIF(C1:C3,"営業",B1)',
    'AVERAGEIF(A1:A3,">1",B1)',
    'AVERAGEIF(C1:C3,"営業",B1:B2)',
    'SUMIFS(B1:B3,C1:C3,"営業",A1:A3,">1")',
    "COUNTIF(A1:A4,0)",
    'COUNTIF(A1:A4,"")',
    'COUNTIF(A1:A4,"<>0")',
    'COUNTIF(A1:A4,"<>")',
    'COUNTIF(A1:A4,"<4")',
    "COUNTIF(D1:D3,123)",
    'COUNTIF(D1:D3,"123")',
    'COUNTIF(D1:D3,"00123")',
    'COUNTIF(D1:D3,"*")',
    "COUNTIF(D1:D3,TRUE)",
    'COUNTIF(D1:D3,">0")',
    'COUNTIF(C1:C3,"営*")',
    'COUNTIF(C1:C3,"<>営*")',
    'COUNTIF(C1:C3,"*?")',
    'SUMIF(A1:A3,"<2",B1:B3)',
    'SUMIF(A1:A3,"<=3",B1:B3)',
    'COUNTIFS(A1:A3,">0",C1:C3,"営*")',
    'MAXIFS(B1:B3,C1:C3,"営業")',
    'MINIFS(B1:B3,C1:C3,"営業")',
    'AVERAGEIFS(B1:B3,A1:A3,">1")',
    'SUMPRODUCT((C1:C3="営業")*B1:B3)',
    'SUMPRODUCT(--(C1:C3="営業"),B1:B3)',
    "SUMPRODUCT(A1:A3,B1:B3)",
]
FINANCIAL = [
    f"{fn}({n},{digits})"
    for fn in ["ROUND", "ROUNDUP", "ROUNDDOWN"]
    for n in ["2.505", "-1.105", "6999.5", "-1999.5", "0", "0.01", "100001"]
    for digits in [-2, 0, 2]
]
FINANCIAL += [
    f"{fn}({n},{digits})"
    for fn in ["ROUND", "ROUNDUP", "ROUNDDOWN"]
    for n in ["25.45", "-25.45"]
    for digits in ["1.5", "-1.5"]
]
FINANCIAL += [
    f"PMT({rate},{nper},10000,200,{start})"
    for rate in ["0.005", "0.001", "-0.002", "0"]
    for nper in [12, 36, 60]
    for start in [0, 1]
]
FINANCIAL += [
    "PMT(0.01,12,10000,,1)",
    "PMT(0.01,12,10000,0,2)",
    "NPV(0.1,B1:B3)",
    "NPV(0,100,200)",
    "IRR(E1:E3)",
    "IRR(E1:E3,0)",
    "NPV(-0.05,E1:E3)",
]
DATES = [
    f"{name}(DATE({y},{m},{d}),{n})"
    for y, m, d in [(2024, 2, 29), (2024, 3, 1), (2025, 12, 31), (2026, 1, 1), (2026, 5, 2)]
    for name in ["WORKDAY", "EOMONTH"]
    for n in [-5, -1, 0, 1, 3, 15]
]
DATES += [
    f"NETWORKDAYS(DATE(2026,5,{i}),DATE(2026,5,{j}),DATE(2026,5,5))" for i in [1, 2, 3, 7] for j in [1, 3, 6, 29]
]
AGGREGATE = [
    f"SUBTOTAL({code},{area})" for code in [*range(1, 12), *range(101, 112)] for area in ["A1:A3", "B1:B3"]
]
TYPES = [
    "IFERROR(1/0,0)",
    "IFNA(1/0,0)",
    "IFERROR(A4,1)",
    'SUM(TRUE,"1",D1:D3)',
    "IF(0,1,2)",
    "NOT(0)",
    "IF(TRUE,,10)",
    "IF(FALSE,1,)",
    "IF(A4,1,2)",
    'IF(1,"費用","")',
    'TEXTJOIN("・",TRUE,C1:C3)',
    'TRIM("   営業  総務   ")',
    '"00123"&"円"',
    "D1+1",
    'B1&"円"',
    "AVERAGE(A4,B1:B3)",
    "MEDIAN(A1:A3,B1:B3)",
    'TEXT(1500,"#,##0")',
    'TEXT(5,"00000")',
    'TEXT(0.1,"0%")',
    'TEXT(0.025,"0.0%")',
    'TEXT(DATE(2024,2,29),"yyyy/mm/dd")',
    'RIGHT("旅費",1.5)',
    'LEFT("出張規程",2.9)',
    'MID("出張規程",1.5,2.9)',
    'FIND("費","旅費",1.2)',
    'SUBSTITUTE("あいうい","い","え",1.5)',
]

DUPLICATES = [
    f"MATCH({n},{{{seq}}},{order})"
    for seq, order in [("1;1;1;2;2;3;3;3;3", 1), ("3;3;3;3;2;2;1;1;1", -1)]
    for n in [0, 1, 1.5, 2, 2.5, 3, 4]
]
NUMERIC_CRITERIA = [
    f'COUNTIF({rng},"{crit}")'
    for rng in ["D1:D3", "B1:B3", "C1:C3"]
    for crit in [
        "=123",
        "<>123",
        "<>0123",
        "<>",
        "=00123",
        ">0",
        "<130",
        ">=0",
        "<=123",
        "<a",
        "<z",
        ">A",
        "<>0",
        "0020",
        "=0020",
        "*",
        "=TRUE",
        "<>TRUE",
    ]
]
SELECTIONS = [
    "INDEX(A1:B3,1)",
    "INDEX(A1:B3,3)",
    "INDEX(A1:B3,3,)",
    "INDEX(A1:B3,0)",
    "INDEX(A1:B3,0,0)",
    "INDEX(A1:B3,,1)",
    "INDEX(A1:B3,,2)",
    "INDEX(A1:B1,1)",
    "INDEX(A1:B1,1,2)",
    "INDEX(A1:B1,2,1)",
    "INDEX(A1:B1,2,)",
    "INDEX(A1:A3,,2)",
    "INDEX(A1:A3,0,1)",
    "INDEX(A1:A3,3,0)",
    "INDEX(A1:B3,2,0)",
    "INDEX(A1:B3,-1,1)",
    "INDEX(A1:B3,2,-1)",
    "INDEX({1,2;3,4},1)",
    "INDEX({1,2;3,4},2)",
    "INDEX({1,2;3,4},2,1)",
    "INDEX({1,2;3,4},1,0)",
    "SUM(INDEX(A1:B3,1))",
    "SUM(INDEX(A1:B3,2))",
    "SUM(INDEX(A1:B3,2,))",
    "SUM(INDEX(A1:B3,0,0))",
    "SUM(INDEX(A1:B3,0))",
    "SUM(INDEX(A1:B1,2,))",
    "SUM(INDEX(A1:B1,0))",
    "SUM(INDEX(A1:B1,2))",
    "SUM(INDEX(A1:A3,,1))",
    "SUM(INDEX({1,2;3,4},2))",
    "SUM(INDEX({1,2;3,4},0,0))",
    "SUM(INDEX({1,2;3,4},,2))",
    "INDEX(A1:B1,3)",
    "INDEX(A1:B1,2,2)",
    "INDEX(A1:A3,2,2)",
    "INDEX(A1:A3,0,-1)",
]
EMPTY_AND_FORMAT = [
    'TRIM("　営業　")',
    'TRIM("  営業　 開発   ")',
    "PMT(0.01,12,10000,0,-1)",
    "PMT(0.01,12,10000,0,0.1)",
    "PMT(0.01,12,10000,0,1)",
    "PMT(0.01,12,10000,0,0)",
    "PMT(0.01,12,10000,0,TRUE)",
    'INDEX(D1:D3,3)=""',
    'IFERROR(A4,1)=""',
    'IFNA(A4,1)=""',
    "IFNA(A4,1)",
    "IFERROR(1,2)",
    'IF(TRUE,A4,FALSE)=""',
    "AVERAGE(INDEX(D1:D3,3),1)",
    'VLOOKUP(3,A1:D3,4,FALSE)=""',
    "VLOOKUP(3,A1:D3,4,FALSE)",
    "MATCH(2,A1:A3,2)",
    "MATCH(1.5,A1:A3,1.5)",
    "MATCH(2.5,A1:A3,-2)",
    'TEXT(0,"000")',
    'TEXT(-7,"0000")',
    'TEXT(2.5,"000")',
    'TEXT(0.012,"000")',
    'TEXT(60,"yyyy-mm-dd")',
    'TEXT(1,"yyyy/m/d")',
    'TEXT(0,"yyyy/mm/dd")',
    'TEXT(61,"yyyy年m月d日")',
    'TEXT(1.5,"hh:mm")',
    'TEXT(1.55,"hh:mm:ss")',
    'TEXT(1.5,"[h]:mm")',
    'TEXT(0.5,"h:mm")',
    'TEXT(0.125,"h:mm:ss")',
    'TEXT(0.25,"0.00%")',
    'TEXT(3.5,"000.00")',
    "SUBTOTAL(9.5,B1:B3)",
    "ROUND(123,16)",
    "ROUND(123,-16)",
    'RIGHT("旅費",0.7)',
    'RIGHT("旅費",-0.8)',
    'FIND("旅","旅費",0.9)',
]
RELATIVE_SUMS = [
    'SUMIF(A1:A3,">0",B2)',
    'AVERAGEIF(A1:A3,">0",B2)',
    'COUNTIF(A1:A3,"*")',
    'COUNTIF(D1:D3,">=00123")',
    'SUMIF(C1:C3,"営業",B2:B3)',
    "COUNTIFS(D1:D3,123)",
    "SUMIFS(B1:B3,D1:D3,123)",
    'COUNTIF(D1:D3,"<1234")',
    'MAXIFS(B1:B3,D1:D3,"123")',
    'SUMIF(A1:B3,">0",B1)',
    'SUMIF(C1:C3,"営業",B1:B1)',
    'SUMIF(C1:C3,"営業",$B$1)',
    'AVERAGEIF(A1:A3,">0",B1:B1)',
]

FORMATS = [
    'TEXT(0.0005,"hh:mm")',
    'TEXT(0.001,"hh:mm")',
    'TEXT(0.00069,"hh:mm")',
    'TEXT(0.99999,"hh:mm")',
    'TEXT(1.005,"[h]:mm")',
    'TEXT(1.005,"[h]:mm:ss")',
    'TEXT(0.5,"hh:mm:ss")',
    'TEXT(1,"yyyy-mm-dd")',
    'TEXT(-1,"yyyy/mm/dd")',
    'TEXT(59,"yyyymmdd")',
    'TEXT(1,"yyyy年mm月dd日")',
    'TEXT(12345,"0000")',
    'TEXT(0.125,"0000.00")',
    'TEXT(-0.01,"0000")',
    'TEXT(0,"00.0")',
    'TEXT(-1.555,"000.00")',
    'TEXT(5.5,"000.00")',
    'TEXT(0.123,"000.0%")',
    "ROUND(123.5,18)",
    "ROUNDUP(123,-16)",
    "ROUNDDOWN(123,-16)",
    "ROUND(123,-3)",
    "ROUND(15.05,1.5)",
    "ROUNDUP(0.0000078,6.3)",
    'LEFT("出張規程",-0.5)',
    'MID("出張規程",1.3,-0.1)',
    'MID("出張規程",0.99,2.8)',
    'RIGHT("旅費",10000)',
    'TRIM("　 営 業　　開発　 ")',
    'TRIM("A　 B")',
    'TRIM("A 　B")',
    'TRIM("A　　B")',
    'TRIM("  A   B  ")',
    'TRIM("A\t\tB")',
    'IF(TRUE,,FALSE)=""',
    'IF(FALSE,2,)=""',
    'IF(FALSE,,)=""',
    'IFERROR(1/0,A4)=""',
]
MODES = [
    "MATCH(1.5,A1:A3,0.2)",
    "MATCH(2.5,A1:A3,0.9)",
    "MATCH(2.5,A1:A3,1.5)",
    "MATCH(2.5,{3;2;1},-2)",
    "MATCH(2.5,{3;2;1},-0.8)",
    "INDEX(A1:B1,,1)",
    "INDEX(A1:B1,,3)",
    "INDEX({1,2},2)",
    "INDEX({1,2},0)",
    "INDEX({1;2},2)",
    "INDEX({1,2;3,4},2,0)",
    "SUM(INDEX(A1:A3,1,))",
    "SUM(INDEX(A1:B3,3,0))",
    "VLOOKUP(3,A1:B3,2,FALSE)",
    "VLOOKUP(2.5,A1:B3,2,2)",
    "VLOOKUP(2,A1:B3,2,0.4)",
    "VLOOKUP(2,{1,100;2,150;2,180;3,200},2,0.4)",
    "MATCH(0,A1:A3,1)",
    "MATCH(4,A1:A3,1)",
    "MATCH(1.5,A1:A3,0)",
    "MATCH(4,{3;2;1},-1)",
    "MATCH(0,{3;2;1},-1)",
    'IFERROR(INDEX(A1:B3,1),"----")',
    "IFERROR(SUM(INDEX(A1:B3,2,0)),0)",
    'MATCH("営業",C1:C3,0)',
]

ERROR_RANGES = [
    "MATCH(5,E10:E12,0)",
    "MATCH(1,E10:E12,0)",
    "MATCH(0,E12:E13,0)",
    "MATCH(5,E10:E12,1)",
    "MATCH(8,E10:E12,1)",
    "MATCH(0,D1:D3,0)",
    "VLOOKUP(5,E10:E12,1,FALSE)",
    "VLOOKUP(5,E10:E12,1,TRUE)",
    "VLOOKUP(1,E10:E12,1,FALSE)",
    "VLOOKUP(2,A1:D3,4,FALSE)",
    "COUNT(INDEX(E10:E12,0))",
    "COUNTA(INDEX(E10:E12,0))",
    "SUM(INDEX(E10:E12,0))",
    "IFERROR(INDEX(E10:E12,1),0)",
    "INDEX(A1:B3,1.5,1.5)",
    "INDEX(A1:B3,0.5,0.5)",
    "INDEX(A1:B3,-0.5,1)",
    "SUM(INDEX(A1:B3,0.5,0.5))",
    'AVERAGEIF(A1:A3,">1",E10)',
    "SUMIF(A1:A3,3,E10)",
    "SUMIF(A1:A3,2,E10)",
    "INDEX(B1:B3,1,0.5)",
    "VLOOKUP(2,A1:B3,-1,FALSE)",
    'MATCH("開発",C1:C3,0)',
    "MATCH(1,A1:A3,0)",
    'VLOOKUP("00123",D1:E3,2,FALSE)',
    'COUNTIF(D1:D3,"<>00123")',
    'COUNTIF(D1:D3,">00123")',
    'COUNTIF(C1:C3,">0")',
    'COUNTIF(C1:C3,">あ")',
    'COUNTIF(D1:D3,"<0")',
    "SUMPRODUCT(A1:A3,B1:B3,1)",
    "IFERROR(VLOOKUP(3,A1:B3,4,FALSE),0)",
    "ROUND(1.259,-0.2)",
    'TEXT(44444,"yyyy年m月d日")',
    'TEXT(61,"yyyy/m/d")',
    'TEXT(0.99999,"[h]:mm:ss")',
    'TEXT(0.99999,"hh:mm:ss")',
    "AVERAGEIF(A1:A3,3,B1)",
    "SUMIF(A1:A3,2,$B$1:$B$2)",
    'AVERAGEIFS(B1:B3,C1:C3,"営*")',
    'IFERROR(VLOOKUP("未申請",C1:D3,2,FALSE),"未登録")',
    'MATCH("開発",C1:C3,0.0)',
    "VLOOKUP(0,A1:B3,2)",
    "MATCH(10,B1:B3,0)",
    "MATCH(20,B1:B3,1)",
    "MATCH(30,B1:B3,1)",
]

ADDITIONAL = (
    LOOKUPS
    + CRITERIA
    + FINANCIAL
    + AGGREGATE
    + TYPES
    + DUPLICATES
    + NUMERIC_CRITERIA
    + SELECTIONS
    + EMPTY_AND_FORMAT
    + RELATIVE_SUMS
    + FORMATS
    + MODES
    + ERROR_RANGES
)
