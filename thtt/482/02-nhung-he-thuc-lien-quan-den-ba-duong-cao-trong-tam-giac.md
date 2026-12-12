---
layout: thtt_article
title: "Những hệ thức liên quan đến ba đường cao trong tam giác"
slug: 02-nhung-he-thuc-lien-quan-den-ba-duong-cao-trong-tam-giac
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Huấn (GV THCS Phan Bội Châu, Tứ Kỳ, Hải Dương)"
issue: 482
month: "08"
year: 2017
magazine_pages: "4–6"
pages: [6, 7, 8]
lang: vi
permalink: /thtt/482/02-nhung-he-thuc-lien-quan-den-ba-duong-cao-trong-tam-giac/
---

Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$ cắt nhau tại trực tâm $H$ và diện tích $S$. Bài viết tổng hợp 13 hệ thức và bất đẳng thức kinh điển gắn với mô hình này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/figures/hinh-01-ba-duong-cao-tam-giac.svg' | relative_url }}" alt="Tam giác nhọn ABC với ba đường cao AD, BE, CF cắt nhau tại H">
  <figcaption>Tam giác nhọn $ABC$ với ba đường cao $AD, BE, CF$ và trực tâm $H$</figcaption>
</figure>

## Danh sách 13 kết quả cần chứng minh

1. $AB^2 + HC^2 = BC^2 + HA^2 = CA^2 + HB^2$.
2. $AB \cdot HC + BC \cdot HA + AC \cdot HB = 4S$.
3. $\left(\dfrac{AE}{AB}\right)^2 = \dfrac{AF \cdot EF}{AC \cdot BC}$.
4. $BH \cdot BE + CH \cdot CF + AH \cdot AD = \dfrac{1}{2}(AB^2 + BC^2 + CA^2)$.
5. $H$ là tâm đường tròn nội tiếp $\triangle DEF$.
6. $AE \cdot CD \cdot BF = AF \cdot BD \cdot CE = DE \cdot EF \cdot DF$.
7. $\dfrac{HB \cdot HC}{AB \cdot AC} + \dfrac{HA \cdot HC}{BA \cdot BC} + \dfrac{HA \cdot HB}{CA \cdot CB} = \dfrac{DH}{AD} + \dfrac{EH}{BE} + \dfrac{FH}{CF}$.
8. $\dfrac{HB \cdot HC}{AB \cdot AC} + \dfrac{HA \cdot HC}{BA \cdot BC} + \dfrac{HA \cdot HB}{CA \cdot CB} = 1$.
9. $\dfrac{AD}{HD} + \dfrac{BE}{HE} + \dfrac{CF}{HF} \ge 9$.
10. $\dfrac{HD}{AH} + \dfrac{HE}{BH} + \dfrac{HF}{CH} \ge \dfrac{3}{2}$.
11. $\dfrac{HA}{BC} + \dfrac{HB}{AC} + \dfrac{HC}{AB} \ge \sqrt{3}$.
12. $\dfrac{S_{DEF}}{S_{ABC}} = 1 - (\cos^2 A + \cos^2 B + \cos^2 C)$.
13. $\dfrac{S_{AEF}}{AH^2} = \dfrac{S_{DBF}}{BH^2} = \dfrac{S_{DCE}}{CH^2}$.

## Hướng dẫn chứng minh

1. Theo định lí Pythagoras: $AB^2 + HC^2 = (AE^2 + BE^2) + (HE^2 + EC^2) = (AE^2 + HE^2) + (BE^2 + EC^2) = AH^2 + BC^2$. Tương tự với $AC^2 + HB^2$.
2. Ta có $BC \cdot HA = BC(AD - HD) = 2S - 2S_{HBC}$. Cộng ba hệ thức tương tự: $AB \cdot HC + BC \cdot HA + AC \cdot HB = 6S - 2(S_{HBC} + S_{HAB} + S_{HAC}) = 4S$.
3. Từ $\triangle AEF \sim \triangle ABC \Rightarrow \dfrac{AE}{AB} = \dfrac{EF}{BC} = \dfrac{AF}{AC}$, suy ra $\left(\dfrac{AE}{AB}\right)^2 = \dfrac{AF \cdot EF}{AC \cdot BC}$.
4. Do $\triangle BDH \sim \triangle BEC$ và $\triangle CDH \sim \triangle CFB$ nên $BH \cdot BE + CH \cdot CF = BC(BD + CD) = BC^2$. Cộng ba hệ thức tương tự rồi chia đôi.
5. Tứ giác $BDHF$ và $BCEF$ nội tiếp nên $\widehat{HFD} = \widehat{DBH} = \widehat{HFE}$, suy ra $FH$ là phân giác $\widehat{DFE}$. Tương tự $EH$ là phân giác $\widehat{DEF}$, nên $H$ là tâm nội tiếp $\triangle DEF$.
6. Từ các cặp đồng dạng $\triangle AEF, \triangle CDE, \triangle BDF \sim \triangle ABC$ nhân ba tỉ số tương ứng thu được $\dfrac{AE \cdot CD \cdot BF}{AB \cdot AC \cdot BC} = \dfrac{AF \cdot CE \cdot BD}{AC \cdot BC \cdot AB} = \dfrac{EF \cdot DE \cdot DF}{BC \cdot AB \cdot AC}$.
7. Từ $\triangle DHC \sim \triangle DBA$ và $\triangle DBH \sim \triangle DAC$ suy ra $\dfrac{HC \cdot HB}{AB \cdot AC} = \dfrac{HD}{AD}$. Cộng ba hệ thức tương tự.
8. Từ câu 7: $\dfrac{HB \cdot HC}{AB \cdot AC} = \dfrac{HD}{AD} = \dfrac{S_{BHC}}{S_{ABC}}$; cộng ba tỉ số diện tích bằng $1$.
9. Vì $\dfrac{HD}{AD} + \dfrac{HE}{BE} + \dfrac{HF}{CF} = 1$, áp dụng BĐT $(x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9$ suy ra đpcm (dấu bằng khi $\triangle ABC$ đều).
10. Đặt $S_1 = S_{HBC}, S_2 = S_{HAC}, S_3 = S_{HAB}$. Khi đó $\dfrac{HD}{HA} = \dfrac{S_1}{S_2 + S_3}$; áp dụng BĐT Nesbitt $\dfrac{S_1}{S_2 + S_3} + \dfrac{S_2}{S_3 + S_1} + \dfrac{S_3}{S_1 + S_2} \ge \dfrac{3}{2}$.
11. Đặt $BC = a, AC = b, AB = c$ và $HA = x, HB = y, HC = z$. Theo câu 8: $\dfrac{xy}{ab} + \dfrac{yz}{bc} + \dfrac{zx}{ca} = 1$. Từ $\left(\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c}\right)^2 \ge 3\left(\dfrac{xy}{ab} + \dfrac{yz}{bc} + \dfrac{zx}{ca}\right) = 3$ suy ra $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} \ge \sqrt{3}$.
12. $\dfrac{S_{AEF}}{S_{ABC}} = \dfrac{AE \cdot AF}{AB \cdot AC} = \cos^2 A$; tương tự $\dfrac{S_{BDF}}{S_{ABC}} = \cos^2 B$, $\dfrac{S_{CED}}{S_{ABC}} = \cos^2 C$. Trừ từ $1$ cho kết quả.
13. Từ $\triangle AFH \sim \triangle CDH \Rightarrow \dfrac{AF}{CD} = \dfrac{AH}{CH}$ và $\triangle AEF \sim \triangle DEC \Rightarrow \dfrac{S_{AEF}}{S_{DEC}} = \dfrac{AF^2}{CD^2} = \dfrac{AH^2}{CH^2}$. Tương tự với $\dfrac{S_{AEF}}{S_{DBF}} = \dfrac{AH^2}{BH^2}$.
