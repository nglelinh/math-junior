---
layout: thtt_article
title: "Những câu chuyện thú vị xung quanh bài toán chia ba một góc"
slug: 07-nhung-cau-chuyen-thu-vi-xung-quanh-bai-toan-chia-ba-mot-goc
section: "Lịch sử toán học"
author: "Lê Quốc Hán (GV Khoa Toán, ĐH Vinh, Nghệ An)"
issue: 489
month: "03"
year: 2018
magazine_pages: "18–21"
pages: [20, 21, 22, 23]
lang: vi
permalink: /thtt/489/07-nhung-cau-chuyen-thu-vi-xung-quanh-bai-toan-chia-ba-mot-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

### 1. Các dụng cụ dựng hình Euclid
Dụng cụ dựng hình Euclid gồm cây thước kẻ không chia vạch và chiếc compa. Với thước kẻ, ta được phép vẽ một đường thẳng đi qua hai điểm phân biệt cho trước; với compa, ta được phép vẽ đường tròn có tâm tại một điểm cho trước và đi qua điểm thứ hai bất kỳ.

Nếu dùng thước kẻ có đánh dấu (có ly tắc) thì có thể chia ba một góc bất kỳ cho trước, chẳng hạn như sau:

**Bài toán.** Chia góc $\widehat{xOy}$ cho trước thành ba phần bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-07-01.svg' | relative_url }}" alt="Chia ba góc bằng thước kẻ có đánh dấu">
</figure>

**Lời giải.** Dựng đường tròn tâm $O$, bán kính tùy ý cắt $Ox$ tại $A$, cắt $Oy$ tại $B$ và cắt tia đối của $Oy$ tại $C$. Trên $Ox$ dựng điểm $D$ sao cho $ED = OC$, trong đó $E$ là giao điểm của $CD$ với đường tròn $(O)$. Kẻ tia $Oz \parallel CD$, khi đó $\widehat{DOz} = \dfrac{1}{3}\widehat{xOy}$.

Thật vậy, vì $ED = OC = OE$ nên $\triangle OED$ cân tại $E$, suy ra $\widehat{EDO} = \widehat{EOD} = \dfrac{1}{2}\widehat{OEC} = \dfrac{1}{2}\widehat{DCO}$. Lại có $\widehat{EDO} = \widehat{DOz}$ và $\widehat{zOy} = \widehat{DCO}$ (vì $Oz \parallel CD$). Từ đó $\widehat{DOz} = \dfrac{1}{2}\widehat{zOy}$, suy ra $\widehat{DOz} = \dfrac{1}{3}\widehat{xOy}$.

### 2. Ba bài toán nổi tiếng về dựng hình Euclid
1. **Gấp đôi một khối lập phương:** dựng cạnh của khối lập phương có thể tích gấp hai lần thể tích một khối lập phương cho trước.
2. **Chia ba một góc:** chia một góc bất kỳ thành ba phần bằng nhau.
3. **Cầu phương một vòng tròn:** dựng hình vuông có diện tích bằng diện tích một hình tròn cho trước.

### 3. Tính bất khả thi bằng các dụng cụ Euclid
Năm 1882, nhà toán học Đức **Ferdinand von Lindemann** (1852 – 1939) chứng minh $\pi$ là số siêu việt, suy ra $\sqrt{\pi}$ cũng là số siêu việt. Đến thế kỷ XIX, hai định lý quan trọng được thiết lập:

- **Định lý 1.** Số đo bất kỳ chiều dài nào dựng được bằng dụng cụ Euclid từ chiều dài đơn vị đều là số đại số. *(Bác bỏ bài toán Cầu phương một vòng tròn, vì cần dựng $\sqrt{\pi}$.)*
- **Định lý 2.** Từ chiều dài đơn vị không thể dựng được bằng dụng cụ Euclid độ dài là nghiệm của một phương trình bậc ba hệ số hữu tỷ không có nghiệm hữu tỷ. *(Bác bỏ bài toán Gấp đôi khối lập phương $x^3 - 2 = 0$, và bài toán Chia ba góc $60^\circ$.)*

Thật vậy, với $\theta = 20^\circ$ và $x = \cos 20^\circ$, từ $\cos 3\theta = 4\cos^3\theta - 3\cos\theta = \dfrac{1}{2}$ ta có $8x^3 - 6x - 1 = 0$. Đặt $t = 2x$ được $t^3 - 3t - 1 = 0$, phương trình này không có nghiệm hữu tỷ nên $x = \cos 20^\circ$ không dựng được bằng thước và compa.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-07-02.svg' | relative_url }}" alt="Minh họa không thể chia ba góc 60 độ bằng thước và compa">
</figure>

Lưu ý rằng không phải *không có góc nào* chia ba được (ví dụ $45^\circ, 90^\circ$ đều chia ba được), mà là *không phải mọi góc* đều chia ba được bằng thước và compa.

### 4. Phương pháp tiệm cận và đường conchoit
Xét góc nhọn $\widehat{ABC}$ là góc giữa đường chéo $BA$ và cạnh $BC$ của hình chữ nhật $BCAD$. Kẻ đường thẳng qua $B$ cắt $CA$ tại $E$ và $DA$ kéo dài tại $F$ sao cho $EF = 2BA$. Gọi $G$ là trung điểm $EF$, khi đó $EG = GF = GA = AB$ nên $\widehat{ABG} = \widehat{AGB} = \widehat{GAF} + \widehat{GFA} = 2\widehat{GFA} = 2\widehat{GBC}$, tức $BF$ chia ba $\widehat{ABC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-07-03.svg' | relative_url }}" alt="Bài toán tiệm cận chia ba góc">
</figure>

**Đường conchoit của Nicomedes** (khoảng 240 TCN): Cho đường thẳng $c$, điểm $O \notin c$ và độ dài $k$. Với $P \in c$, trên tia $OP$ lấy $Q$ sao cho $PQ = k$. Quỹ tích $Q$ là một nhánh đường conchoit cực $O$, hằng số $k$. Để chia ba $\widehat{AOB}$, dựng $MN \perp OA$ cắt $OA, OB$ tại $D, L$; vẽ conchoit của $MN$ cực $O$, hằng số $2OL$; qua $L$ kẻ đường song song $OA$ cắt conchoit tại $C$. Khi đó $OC$ chia ba $\widehat{AOB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-07-04.svg' | relative_url }}" alt="Chia ba góc bằng đường conchoit của Nicomedes">
</figure>

Ngoài ra còn có *đường bậc hai của Hippias* (khoảng 425 TCN) và *đường xoắn ốc của Archimedes* (khoảng 225 TCN).

### 5. Chia ba góc bằng các cônic và hình nón
- **Pappus (khoảng năm 300 SCN):**
  - Cho $\widehat{AOB}$, vẽ nhánh hypebol đều tâm $O$, tiệm cận $OA$, cắt $OB$ tại $P$. Dựng đường tròn $(P; 2PO)$ cắt hypebol tại $R$. Kẻ $Px \parallel OA$ và $Ry \perp OA$ cắt nhau tại $M$, khi đó $\widehat{AOM} = \dfrac{1}{3}\widehat{AOB}$.
  - Với góc ở tâm $\widehat{AOB}$ và phân giác $OC$, vẽ nhánh hypebol tâm sai $2$, tiêu điểm $A$, đường chuẩn $OC$, cắt cung $AB$ tại $P$; khi đó $\widehat{AOP} = \dfrac{1}{3}\widehat{AOB}$.
- **Aubry (1986):** Dùng hình nón tròn xoay có đường sinh bằng $3$ lần bán kính đáy; đánh dấu cung $AB$ ứng với góc $\widehat{AOB}$ trên đáy, bọc giấy quanh hình nón rồi trải phẳng ra ta được $\widehat{AVB} = \dfrac{1}{3}\widehat{AOB}$.

### 6. Chia ba góc bằng cách xấp xỉ của Albrecht Dürer (1525)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/figures/hinh-07-05.svg' | relative_url }}" alt="Cách chia ba góc gần đúng của Albrecht Durer">
</figure>

Cho góc ở tâm $\widehat{AOB}$ của một đường tròn. Lấy $C$ gần $B$ là điểm chia ba dây $AB$. Kẻ $CD \perp AB$ ($D \in \overset{\frown}{AB}$). Vẽ $(B; BD)$ cắt $AB$ tại $E$. Lấy $F \in EC$ sao cho $EF = \dfrac{1}{3}EC$. Vẽ $(B; BF)$ cắt cung nhỏ $\overset{\frown}{AB}$ tại $G$. Khi đó $OG$ chia ba gần đúng $\widehat{AOB}$ với sai số chỉ khoảng $1''$ cho $\widehat{AOB} = 60^\circ$ và $18''$ cho $\widehat{AOB} = 90^\circ$.
