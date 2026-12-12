---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 27 & Bài toán 29)"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Đậu Công Nho, Lê Mai, Lê Thế Thông"
issue: 506
month: "08"
year: 2019
magazine_pages: "44–45"
pages: [47, 48]
lang: vi
permalink: /thtt/506/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 27

*Cho hình chữ nhật $ABCD$ có $M, N$ theo thứ tự là trung điểm của $AD, BC$. Gọi $E$ là một điểm bất kỳ thuộc tia đối của tia $DC$, $K$ là giao điểm của $EM$ và $AC$. Chứng minh rằng $NM$ là tia phân giác của $\widehat{KNE}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-18-bai-27-h1-h2.svg' | relative_url }}" alt="Hình 1 và Hình 2 giải Bài toán 27">
<figcaption>Hình 1 (Cách 1, 2) và Hình 2 (Cách 3) giải Bài toán 27.</figcaption>
</figure>

### Định hướng 1. Vận dụng tính chất tia phân giác của hai góc kề bù

**Cách 1 (Hình 1).** Gọi $F = KN \cap DC$, $I = AC \cap MN$ thì $IM = IN$. Ta có $MN \parallel CD$ nên tứ giác $EMNF$ là hình thang có hai cạnh bên $EM, FN$ đồng quy tại $K$ và $I$ là trung điểm của $MN$, suy ra $C$ là trung điểm của $EF$. Trong $\triangle ENF$ có $NC$ vừa là đường cao, vừa là đường trung tuyến nên $\triangle ENF$ cân tại $N$, suy ra $NC$ là tia phân giác $\widehat{ENF}$. Mà $NC \perp MN$ (do $NM \perp BC, MN \parallel AB$) $\Rightarrow NM$ là tia phân giác góc ngoài tại $N$ của $\triangle ENF$. Vậy $NM$ là tia phân giác của $\widehat{KNE}$.

### Định hướng 2. Vận dụng định lí đảo về tính chất đường phân giác trong tam giác

**Cách 2 (Hình 1).** Tương tự Cách 1, $C$ là trung điểm của $EF$, và theo bổ đề hình thang thì $KC, FM, EN$ đồng quy. Áp dụng định lí Ceva cho $\triangle KFE$:

$$\frac{KN}{NF} \cdot \frac{FC}{CE} \cdot \frac{EM}{MK} = 1 \Rightarrow \frac{KN}{NF} \cdot \frac{EM}{MK} = 1 \quad (\text{do } CF = CE).$$

Mặt khác $\triangle NFE$ cân tại $N$ nên $NF = NE$, suy ra $\dfrac{KN}{NE} = \dfrac{MK}{ME}$. Từ đó $NM$ là đường phân giác của $\widehat{KNE}$.

### Định hướng 3. Chứng minh $NM$ là đường cao đồng thời là đường trung tuyến của một tam giác

**Cách 3 (Hình 2).** Gọi $I = EN \cap AD$, $H = NK \cap AD$, $F = EM \cap CB$. Do $AD \parallel BC$ nên

$$\frac{IM}{ID} = \frac{NF}{NC}, \quad \frac{HM}{HA} = \frac{NF}{NC} \Rightarrow \frac{IM}{ID} = \frac{MH}{HA} \Rightarrow \frac{MI}{MD} = \frac{HM}{MA}.$$

Vì $MA = MD$ nên $MI = MH$. Lại có $MN \perp HI$, nên trong $\triangle NHI$, $NM$ vừa là đường cao vừa là trung tuyến, suy ra $NM$ là tia phân giác của $\widehat{KNE}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-19-bai-27-h3-h4.svg' | relative_url }}" alt="Hình 3 và Hình 4 giải Bài toán 27">
<figcaption>Hình 3 (Cách 4) và Hình 4 (Cách 5) giải Bài toán 27.</figcaption>
</figure>

**Cách 4 (Hình 3).** Gọi $I = EN \cap AD$, $H = NK \cap AD$. Áp dụng định lí Menelaus cho $\triangle NHI$ với cát tuyến $KME$:

$$\frac{EI}{EN} \cdot \frac{KN}{KH} \cdot \frac{MH}{MI} = 1. \qquad (*)$$

Do $DI \parallel CN$ nên $\dfrac{EI}{EN} = \dfrac{DI}{CN}$ và $\dfrac{KN}{KH} = \dfrac{CN}{AH} \Rightarrow \dfrac{EI}{EN} \cdot \dfrac{KN}{KH} = \dfrac{DI}{AH}$. Thay vào $(*)$ được $\dfrac{DI}{AH} \cdot \dfrac{HM}{MI} = 1 \Rightarrow \dfrac{HM}{AM} = \dfrac{MI}{MD} \Rightarrow HM = MI$. Mà $MN \perp HI$ nên $NM$ là phân giác của $\widehat{KNE}$.

### Định hướng 4. Chứng minh hai góc $\widehat{KNM}$ và $\widehat{MNE}$ cùng bằng một góc thứ ba

**Cách 5 (Hình 4).** Gọi $I = AC \cap MN$ thì $MI \parallel CE$, suy ra $\dfrac{KM}{ME} = \dfrac{KI}{IC}$ (1). Từ $I$ kẻ đường thẳng song song với $CN$ cắt $KN$ tại $H$ thì $\dfrac{KH}{HN} = \dfrac{KI}{IC}$ (2). Từ (1) và (2) suy ra $\dfrac{KM}{ME} = \dfrac{KH}{HN} \Rightarrow MH \parallel EN$ (định lí Thales đảo) $\Rightarrow \widehat{HMN} = \widehat{MNE}$ (so le trong). Lại có $\triangle HMN$ cân tại $H$ nên $\widehat{HMN} = \widehat{HNM} \Rightarrow \widehat{HNM} = \widehat{MNE}$. Vậy $NM$ là tia phân giác của $\widehat{KNE}$.

*ĐẬU CÔNG NHO (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*

*Nhận xét.* Ngoài 5 cách giải trên, Tòa soạn còn nhận được các cách giải tương tự của *Nguyễn Văn Bản* (Điện Biên), *Trương Quang An* (Quảng Ngãi), *Phan Trung Kiên* (Bà Rịa – Vũng Tàu).

*LÊ MAI (Hà Nội)*

## Bài toán 29 (Đề nghị)

*(Mời bạn đọc gửi lời giải về Tòa soạn trước ngày 30/9/2019.)*

Cho khối chóp $S.ABCD$, đáy $ABCD$ là hình bình hành. Một mặt phẳng cắt các đoạn thẳng $SA, SB, SC, SD$ của khối chóp lần lượt tại $A', B', C', D'$ khác với $S$. Chứng minh rằng

$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}.$$

*LÊ THẾ THÔNG (GV THPT Lê Quảng Chí, Kỳ Anh, Hà Tĩnh)*
