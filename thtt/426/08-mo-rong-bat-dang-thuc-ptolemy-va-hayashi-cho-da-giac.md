---
layout: thtt_article
title: "Mở rộng bất đẳng thức Ptolemy và Hayashi cho đa giác"
slug: "08-mo-rong-bat-dang-thuc-ptolemy-va-hayashi-cho-da-giac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Đàm Văn Nhỉ (GV THPT chuyên ĐHSP Hà Nội)"
issue: 426
month: "12"
year: 2012
magazine_pages: "14–15, tiếp tr. 28"
pages: "14–15, 28"
lang: vi
permalink: /thtt/426/08-mo-rong-bat-dang-thuc-ptolemy-va-hayashi-cho-da-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/photos/header-timhieusauthem.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Bài viết bàn về hai hướng mở rộng bất đẳng thức trong tam giác sang đa giác: (1) tăng số đỉnh cho đa giác tùy ý và (2) xây dựng bài toán tổng quát mà bài toán gốc là trường hợp đặc biệt. Ta xét hai kết quả kinh điển:

- **(i) Bất đẳng thức Ptolemy:** Với bốn điểm phân biệt $A, B, C, D$ ta có $AB \cdot CD + AD \cdot BC \ge AC \cdot DB$ (dấu bằng khi tứ giác $ABCD$ nội tiếp). Viết lại dưới dạng chỉnh hình:

$$\frac{AB}{DA \cdot DB} + \frac{BC}{DB \cdot DC} \ge \frac{CA}{DC \cdot DA}.$$

- **(ii) Bất đẳng thức Hayashi:** Với $\triangle ABC$ có các cạnh $a, b, c$ và điểm $M$ tùy ý, ta có $a \cdot MB \cdot MC + b \cdot MC \cdot MA + c \cdot MA \cdot MB \ge abc$. Thật vậy, từ $(x\overrightarrow{MA} + y\overrightarrow{MB} + z\overrightarrow{MC})^2 \ge 0$ suy ra $(x + y + z)(xMA^2 + yMB^2 + zMC^2) \ge a^2 yz + b^2 zx + c^2 xy$; chọn $x = \dfrac{a}{MA}, y = \dfrac{b}{MB}, z = \dfrac{c}{MC}$ rồi nhân với $MA \cdot MB \cdot MC$ ta được đpcm. Viết lại dưới dạng:

$$\frac{1}{AB \cdot AC \cdot MA} + \frac{1}{BC \cdot BA \cdot MB} + \frac{1}{CA \cdot CB \cdot MC} \ge \frac{1}{MA \cdot MB \cdot MC}.$$

Sử dụng số phức, ta mở rộng hai kết quả trên như sau.

**Mệnh đề 1 (Bất đẳng thức Ptolemy cho đa giác).** *Với đa giác $A_1 A_2 \dots A_n$ và điểm $M$ đồng phẳng, ta có*

$$\frac{A_1 A_2}{MA_1 \cdot MA_2} + \frac{A_2 A_3}{MA_2 \cdot MA_3} + \dots + \frac{A_{n-1} A_n}{MA_{n-1} \cdot MA_n} \ge \frac{A_n A_1}{MA_n \cdot MA_1}. \tag{1}$$

*Chứng minh.* Gán tọa vị phức $z_k$ cho $A_k$ và $z$ cho $M$, khi đó $MA_k = |z - z_k|$. Từ đồng nhất thức $\dfrac{z_k - z_h}{(z - z_k)(z - z_h)} = \dfrac{1}{z - z_k} - \dfrac{1}{z - z_h}$, cộng lại ta được

$$\frac{z_1 - z_n}{(z - z_1)(z - z_n)} = \frac{z_1 - z_2}{(z - z_1)(z - z_2)} + \frac{z_2 - z_3}{(z - z_2)(z - z_3)} + \dots + \frac{z_{n-1} - z_n}{(z - z_{n-1})(z - z_n)}.$$

Lấy môđun hai vế và áp dụng bất đẳng thức tam giác cho số phức ta thu ngay được (1). Khi $n = 3$, (1) chính là bất đẳng thức Ptolemy. $\square$

**Thí dụ 1.** *Cho đa giác lồi $A_1 A_2 \dots A_n$ có độ dài cạnh $A_k A_{k+1} = k A_1 A_2$ (quy ước $A_{n+1} \equiv A_1$). Chứng minh rằng không tồn tại điểm $M$ trong mặt phẳng đa giác thỏa mãn*

$$\frac{1}{MA_1 \cdot MA_2} + \frac{2}{MA_2 \cdot MA_3} + \dots + \frac{n - 1}{MA_{n-1} \cdot MA_n} < \frac{n}{MA_n \cdot MA_1}.$$

*Lời giải.* Áp dụng trực tiếp Mệnh đề 1 và rút gọn thừa số $A_1 A_2 > 0$, ta luôn có chiều ngược lại ($\ge$), suy ra đpcm. $\square$

**Thí dụ 2 (Erdős – Mordell).** *Gọi $x, y, z$ là khoảng cách từ điểm $M$ trong $\triangle ABC$ đến $BC, CA, AB$. Chứng minh $MA + MB + MC \ge 2(x + y + z)$.*

*Lời giải.* Kéo dài $AM$ cắt đường tròn ngoại tiếp $(ABC)$ tại $D$, gọi khoảng cách từ $D$ đến $CA, BA$ là $y', z'$. Theo định lí Ptolemy cho tứ giác nội tiếp $ABDC$: $aDA = bDB + cDC$. Lại có $\dfrac{y}{y'} = \dfrac{AM}{AD} = \dfrac{z}{z'}$, suy ra $DC \ge y' = \dfrac{y \cdot DA}{MA}$ và $DB \ge z' = \dfrac{z \cdot DA}{MA}$. Do đó

$$aDA \ge b\frac{zDA}{MA} + c\frac{yDA}{MA} \implies MA \ge z\frac{b}{a} + y\frac{c}{a}.$$

Viết tương tự cho $MB, MC$ rồi cộng lại và dùng AM-GM ta được $MA + MB + MC \ge 2(x + y + z)$. $\square$

**Mệnh đề 2 (Bất đẳng thức Hayashi cho đa giác).** *Với đa giác $A_1 A_2 \dots A_n$ và điểm $M$ tùy ý, ta có*

$$\sum_{k=1}^{n} \frac{1}{MA_k \displaystyle\prod_{\substack{i=1 \\ i \ne k}}^{n} A_i A_k} \ge \frac{1}{\displaystyle\prod_{k=1}^{n} MA_k}.$$

*Chứng minh.* Trước hết ta chứng minh **Bổ đề:** Cho các số phức $z_1, \dots, z_s$ ($s < n$) và $a_1, \dots, a_n$ đôi một phân biệt với $z_i + a_j \ne 0$. Khai triển phân thức hữu tỉ:

$$\frac{(z - z_1)(z - z_2)\cdots(z - z_s)}{(z + a_1)(z + a_2)\cdots(z + a_n)} = \sum_{k=1}^{n} \frac{x_k}{z + a_k}.$$

Quy đồng và lần lượt thay $z = -a_k$ ($k = 1, \dots, n$) thu được

$$x_k = \frac{(-1)^{s + k - 1}\displaystyle\prod_{i=1}^{s}(a_k + z_i)}{\displaystyle\prod_{i=1}^{k-1}(a_k - a_i)\prod_{i=k+1}^{n}(a_i - a_k)}.$$

Lấy môđun hai vế ta suy ra bất đẳng thức bổ đề:

$$\sum_{k=1}^{n} \frac{\displaystyle\prod_{i=1}^{s}|a_k + z_i|}{\left(\displaystyle\prod_{i=1}^{k-1}|a_k - a_i|\prod_{i=k+1}^{n}|a_i - a_k|\right)|z + a_k|} \ge \frac{|z - z_1|\cdots|z - z_s|}{|z + a_1|\cdots|z + a_n|}.$$

Áp dụng bổ đề với trường hợp tử số bằng $1$ ($s = 0$), gán tọa vị $a_k$ cho $A_k$ và $z$ cho $M$:

$$\frac{1}{(a_1 - z)(a_2 - z)\cdots(a_n - z)} = \sum_{k=1}^{n} \frac{1}{\left(\displaystyle\prod_{i \ne k}(a_i - a_k)\right)(a_k - z)}.$$

Lấy môđun hai vế ta thu ngay được bất đẳng thức Mệnh đề 2. Khi $n = 3$, ta trở lại bất đẳng thức Hayashi cho tam giác. $\square$

**Thí dụ 3.** *Cho tam giác $ABC$ không tù có ba cạnh $a, b, c$. Với mọi điểm $M$ trong miền tam giác, ta có $aMB \cdot MC + bMC \cdot MA + cMA \cdot MB \ge abc$, đẳng thức xảy ra khi $M$ là trực tâm $\triangle ABC$.*

*Lời giải.* Khi $M \equiv H$ (trực tâm $\triangle ABC$), ta có $aHB \cdot HC = 2R \cdot HB \cdot HC \sin A = 4R S_{HBC}$. Tương tự $bHC \cdot HA = 4R S_{HAC}$ và $cHA \cdot HB = 4R S_{HAB}$. Cộng lại được $4R S_{ABC} = abc$. $\square$
