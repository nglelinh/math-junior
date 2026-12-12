---
layout: thtt_article
title: "Tổng quát một bài toán trong Kỳ thi Olympic Hình học Sharygin 2017"
slug: 05-tong-quat-mot-bai-toan-trong-ky-thi-olympic-hinh-hoc-sharygin-2017
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng (Hà Nội)"
issue: 494
month: "08"
year: 2018
magazine_pages: "10–11"
pages: [12, 13]
lang: vi
permalink: /thtt/494/05-tong-quat-mot-bai-toan-trong-ky-thi-olympic-hinh-hoc-sharygin-2017/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

Trong Kỳ thi Olympic Hình học Sharygin năm 2017 vòng cuối cùng, tác giả *Trần Quang Hùng* có đề xuất bài toán như sau:

**Bài toán 1** *(Bài toán 8.8 Olympic Hình học Sharygin 2017 vòng cuối cùng)*. *Cho hình vuông $ABCD$, và $P$ là một điểm nằm trên cung nhỏ $CD$ của đường tròn ngoại tiếp hình vuông. Các đường thẳng $PA, PB$ cắt các đường chéo $BD, AC$ lần lượt tại các điểm $K, L$. Các điểm $M, N$ lần lượt là hình chiếu của $K, L$ trên $CD$, và $Q$ là giao điểm của $KN$ và $ML$. Chứng minh rằng đường thẳng $PQ$ chia đôi đoạn thẳng $AB$.*

Đây là bài toán cuối của ngày thi thứ 2 dành cho học sinh lớp 8. Được xem là bài thi khó nhất trong ngày. Bài toán được đề nghị một lời giải rất ngắn gọn và đẹp bởi nhà hình học người Nga *Alexey Zaslavsky*. Ông là một trong những người sáng lập ra cuộc thi *Olympic Hình học Sharygin*. Dựa trên bổ đề được đề xuất trong lời giải, tác giả *Trần Quang Hùng* đã đề xuất một bài toán tổng quát hơn trên lục giác nội tiếp cùng với bổ đề tổng quát hơn như sau:

**Bài toán 2** *(Mở rộng)*. *Cho lục giác $ABCDEF$ nội tiếp có $AB = CD = EF$ và $BC = DE$. $P$ là một điểm di chuyển trên cung nhỏ $\wideparen{AF}$ của đường tròn ngoại tiếp lục giác. $PC, PD$ lần lượt cắt $AE, FB$ tại $M, N$; $K, L$ theo thứ tự là hình chiếu của $M, N$ lên cạnh $AF$; $ML$ cắt $NK$ tại $Q$. Chứng minh rằng đường thẳng $PQ$ chia đôi đoạn thẳng $CD$.*

Chúng ta cũng đưa ra một bổ đề tổng quát hơn cho lời giải, ý tưởng chính trong bổ đề này vẫn bắt nguồn từ bổ đề của *Alexey Zaslavsky*.

**Bổ đề.** *Cho tam giác $ABC$ có các điểm $E, F$ lần lượt nằm trên đường thẳng $CA, AB$ sao cho $BE, CF$ cắt nhau trên đường trung trực của cạnh $BC$. $L, K$ theo thứ tự là hình chiếu của $E, F$ trên $BC$. $EK$ cắt $FL$ tại $I$. Chứng minh rằng đường thẳng $AI$ chia đôi đoạn thẳng $BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-04-sharygin-bo-de.svg' | relative_url }}" alt="Hình vẽ Bổ đề với tam giác ABC và các điểm E, F, K, L, H, I, M, N">
<figcaption>Hình vẽ Bổ đề.</figcaption>
</figure>

**Lời giải.** Gọi $H$ là hình chiếu của $I$ trên $BC$. Đường thẳng qua $I$ song song với $BC$ cắt $AE, AF$ lần lượt tại $N, M$. Ta thấy

$$\frac{IM}{BL} = \frac{FI}{FL} = \frac{KI}{KE} = \frac{IH}{LE}.$$

Chứng minh tương tự ta cũng có $\dfrac{IN}{CK} = \dfrac{IH}{KF}$.

Từ đó chú ý hai tam giác vuông $CKF$ và $BLE$ đồng dạng (g.g) nên

$$\frac{IM}{IN} = \frac{BL}{CK} \cdot \frac{KF}{LE} = \frac{BL}{LE} \cdot \frac{KF}{CK} = 1.$$

Do $I$ là trung điểm của $MN$ nên đường thẳng $AI$ chia đôi đoạn thẳng $BC$. Bổ đề được chứng minh.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-05-sharygin-bai2.svg' | relative_url }}" alt="Lục giác nội tiếp ABCDEF và điểm P trên cung nhỏ AF cho Bài toán 2">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải bài toán 2.** Giả sử $PC, PD$ cắt $AF$ lần lượt tại $S, T$. Do $CD = EF$ nên $\widehat{CPD} = \widehat{EAF}$, suy tứ giác $PTMA$ nội tiếp. Tương tự có tứ giác $PSNF$ nội tiếp. Do đó

$$\widehat{MTS} = \widehat{MPA} = \widehat{NPF} = \widehat{NSF},$$

Ta suy ra $SN, TM$ cắt nhau trên trung trực của $ST$. Áp dụng bổ đề trên cho tam giác $PST$ dễ suy ra đường thẳng $PQ$ chia đôi đoạn thẳng $ST$, hay $PQ$ chia đôi đoạn thẳng $CD$. Ta hoàn thành việc chứng minh bài toán 2.

**Nhận xét.** Việc mở rộng bổ đề và bài toán có một ý nghĩa khá thú vị. Phép chứng minh bổ đề trên chỉ cần sử dụng kiến thức hình học lớp 8. Mặt khác một trường hợp riêng của bài toán mở rộng trên là trường hợp hình thang cân nội tiếp đường tròn với ba cạnh bằng nhau. Đó cũng là một bài toán thú vị. Sau đây là một khai thác mô hình này của bạn *Đỗ Xuân Long*, một học trò của tác giả.

**Bài toán 3** *(Phát triển)*. *Cho lục giác $ABCDEF$ nội tiếp có $AB = CD = EF$ và $BC = DE$. $P$ là một điểm di chuyển trên cung nhỏ $\wideparen{AF}$ của đường tròn ngoại tiếp lục giác. $PC, PD$ lần lượt cắt $AE, FB$ tại $M, N$; $K, L$ theo thứ tự thuộc các cạnh $AB, EF$ sao cho $MK \parallel NL \parallel AF$; $PC, PD$ lần lượt cắt $AF$ tại $S, T$; $KS$ cắt $LT$ tại $Q$. Chứng minh rằng đường thẳng $PQ$ chia đôi đoạn thẳng $CD$.*

Chúng tôi xin giới thiệu lời giải của bạn *Nguyễn Tiến Dũng*, cũng là một học trò của tác giả.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/figures/hinh-06-sharygin-bai3.svg' | relative_url }}" alt="Lục giác nội tiếp ABCDEF với các điểm K, L, M, N, S, T, Q, X, Y cho Bài toán 3">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.** Giả sử $KS, LT$ lần lượt cắt $PD, PC$ tại $X, Y$. Ký hiệu $[ABC]$ là diện tích có hướng của $\triangle ABC$. Dễ thấy

$$\frac{XP}{XT} = \frac{[KSP]}{[KST]} = \frac{[KSP]}{[KSM]} \cdot \frac{[KSM]}{[KST]} = \frac{SP}{SM} \cdot \frac{KM}{ST}.$$

Chứng minh tương tự ta cũng có

$$\frac{YP}{YS} = \frac{TP}{TN} \cdot \frac{LN}{TS}.$$

Chú ý rằng $\triangle AMK \backsim \triangle FNL$. Từ các tứ giác $AMTP$ và $FNSP$ nội tiếp, ta thu được:

$$\frac{TN}{NF} = \frac{ST}{SP} \Rightarrow SP \cdot TN = NF \cdot ST;$$

$$\frac{SM}{MA} = \frac{ST}{TP} \Rightarrow TP \cdot SM = MA \cdot ST.$$

Từ đó

$$\frac{XP}{XT} : \frac{YP}{YS} = \frac{SP \cdot TN}{TP \cdot SM} \cdot \frac{MK}{NL} = \frac{NF}{MA} \cdot \frac{MA}{NF} = 1.$$

Do đó $\dfrac{XP}{XT} = \dfrac{YP}{YS}$ nên $XY \parallel ST$ (theo định lý Thales đảo) ta suy ra đường thẳng $PQ$ chia đôi đoạn thẳng $ST$ hay $PQ$ chia đôi đoạn thẳng $CD$.

**Nhận xét.** Với bài toán tổng quát trên lục giác nội tiếp (Bài toán 3), các bạn hoàn toàn có thể thu được các trường hợp riêng đẹp trên hình thang cân và hình vuông. Trên cấu hình của bài toán trong kỳ thi Olympic Hình học Sharygin năm 2017 về hình vuông và bài tổng quát cho lục giác nội tiếp $ABCDEF$ thỏa mãn $AB = CD = EF$ và $BC = DE$, vẫn còn nhiều chi tiết có thể khai thác được, các bạn hãy tìm tòi thêm cho mình các bài toán hay.
