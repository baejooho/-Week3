# 3.12.3 관심 학과들 경쟁률 분석

`shingu_2023.xlsx`의 `shingu_dept` 시트에서 아래 4개 학과의 2023 경쟁률과 증감률을 그립니다.

- IT소프트웨어과
- AI소프트웨어과
- VR게임콘텐츠과
- 정보통신보안과

## 실행

VS Code에서 `3.12.3_관심학과_경쟁률_분석.ipynb`를 열거나:

```bash
python shingu_focus_depts.py
```

엑셀 파일 이름을 `shingu_2023.xlsx`로 두고, 같은 폴더에서 실행하세요.
시트 이름이 다르면 아래처럼 확인합니다.

```python
import pandas as pd
print(pd.ExcelFile('shingu_2023.xlsx').sheet_names)
```
