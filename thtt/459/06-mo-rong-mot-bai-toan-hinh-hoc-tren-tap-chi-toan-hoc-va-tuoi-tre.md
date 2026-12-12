---
layout: thtt_article
title: "Mở rộng một bài toán hình học trên Tạp chí Toán học và Tuổi trẻ"
slug: "06-mo-rong-mot-bai-toan-hinh-hoc-tren-tap-chi-toan-hoc-va-tuoi-tre"
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng"
issue: 459
month: "09"
year: 2015
magazine_pages: "10–13"
pages: "10–13"
lang: vi
permalink: /thtt/459/06-mo-rong-mot-bai-toan-hinh-hoc-tren-tap-chi-toan-hoc-va-tuoi-tre/
---

*TRẦN QUANG HÙNG (GV THPT chuyên KHTN, ĐHQG Hà Nội)*

**Tóm tắt.** Bài viết này đưa ra tổng quát cho một bài toán hay được nhiều bạn đọc quan tâm trên Tạp chí Toán học và Tuổi trẻ với phép chứng minh thông qua *tính chất chùm điều hòa* và ứng dụng *bổ đề E.R.I.Q*, thêm vào đó là một vài ứng dụng của bài tổng quát.

Trên Tạp chí TH&amp;TT số 402 tháng 12 năm 2010 trong mục Đề ra kỳ này có bài toán hay như sau của TS. *Nguyễn Minh Hà*.

**Bài toán 1** *(Bài T9/402, TH&amp;TT tháng 12 năm 2010)*. Cho tam giác nhọn $ABC$ đường cao $AD$. $M$ là một điểm thuộc đoạn $AD$. Các đường thẳng $BM, CM$ theo thứ tự cắt $AC, AB$ tại $E, F$; $DE, DF$ theo thứ tự cắt các đường tròn đường kính $AB, AC$ lần lượt tại $K, L$. Chứng minh rằng đường thẳng nối trung điểm của $EF, KL$ đi qua điểm $A$.

Lời giải bài toán trên đã đăng trên Tạp chí TH&amp;TT số 406 tháng 4 năm 2011. Sau một vài tìm tòi nhỏ, chúng tôi nhận thấy rằng bài toán trên là trường hợp riêng của bài toán sau:

**Bài toán 2.** Cho tam giác $ABC$ và $P$ là điểm bất kỳ trong mặt phẳng. $PA, PB, PC$ theo thứ tự cắt $BC, CA, AB$ tại $D, E, F$; $PA$ cắt $EF$ tại $G$. $H$ là hình chiếu của $G$ trên $BC$; $HE, HF$ lần lượt cắt đường tròn ngoại tiếp các tam giác $HAB, HAC$ tại $M, N$ khác $H$; $HG$ cắt đường thẳng qua $A$ song song với $BC$ tại $Q$. Chứng minh rằng đường thẳng nối trung điểm $MN, EF$ đi qua điểm $Q$.

Để giải bài toán ta sử dụng hai bổ đề sau.

**Bổ đề 2.1.** Cho tam giác $ABC$ và $P$ là điểm bất kỳ trong mặt phẳng. $PA, PB, PC$ lần lượt cắt $BC, CA, AB$ tại $D, E, F$; $PA$ cắt $EF$ tại $G$. $H$ là hình chiếu của $G$ trên $BC$; $HE, HF, HG$ lần lượt cắt đường thẳng qua $A$ song song $BC$ tại $X, Y, Q$ thì $Q$ là trung điểm $XY$ và $HX = HY$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 2.1">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* (h.1) Giả sử $EF \cap BC = R$ ta có hàng điểm điều hòa cơ bản $(BC, DR) = -1$; chiếu xuyên tâm $A$ lên đường thẳng $EF$ ta có $(EF, GR) = -1$ nên chùm $H(EF, GR) = -1$, lại có $HG \perp HR$, nên từ tính chất chùm phân giác suy ra $HG$ là phân giác của $\widehat{EHF}$. Vậy trong tam giác $HXY$ có $HG \equiv HQ$ là đường cao và phân giác, do đó tam giác $HXY$ cân tại $H$, suy ra $Q$ là trung điểm $XY$ và $HX = HY$.

Bổ đề sau được đặt tên là E.R.I.Q bởi kiến trúc sư Hy Lạp *Kostas Vittas* là viết tắt các chữ cái đầu của cụm từ tiếng Anh *"Equal Ratio In Quadrilateral"* tạm dịch là tỷ số bằng nhau trong tứ giác.

**Bổ đề 2.2.** Cho tứ giác $ABCD$, các điểm $M, N$ lần lượt thuộc $AB, CD$ sao cho $\dfrac{\overline{MA}}{\overline{MB}} = \dfrac{\overline{ND}}{\overline{NC}}$ thì các điểm chia các đoạn thẳng $AD, BC$ và $MN$ theo cùng một tỷ số sẽ thẳng hàng.

Bổ đề là kết quả cơ bản, bạn đọc có thể tham khảo nhiều cách chứng minh trong nhiều tài liệu khác nhau. Trở lại bài toán 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải Bài toán 2.** (h.2) Giả sử $AQ$ cắt đường tròn ngoại tiếp các tam giác $HAB, HAC$ lần lượt tại $S, T$. $HE, HF$ lần lượt cắt $AQ$ tại $X, Y$. Ta thấy $A, S, H, M$ thuộc đường tròn $(K)$ ngoại tiếp tam giác $AHB$ và $A, T, H, N$ thuộc đường tròn $(L)$ ngoại tiếp tam giác $AHC$ nên

$$\overline{XS} \cdot \overline{XA} = \overline{XM} \cdot \overline{XH} \quad \text{và} \quad \overline{YT} \cdot \overline{YA} = \overline{YN} \cdot \overline{YH},$$

suy ra

$$\frac{\overline{XS} \cdot \overline{XA}}{\overline{YT} \cdot \overline{YA}} = \frac{\overline{XM} \cdot \overline{XH}}{\overline{YN} \cdot \overline{YH}}. \tag{1}$$

Vì tứ giác $ATCH$ là hình thang cân và có $HQ$ là đường cao nên $\overline{TA} - \overline{CH} = 2\overline{QA}$. Từ đó:

$$\frac{\overline{XE}}{\overline{XH}} = \frac{\overline{XA}}{\overline{XA} + \overline{CH}} = \frac{\overline{XA}}{\overline{XA} + \overline{TA} - 2\overline{QA}} = \frac{\overline{XA}}{\overline{QX} + \overline{QT}} = \frac{\overline{XA}}{-\overline{QY} + \overline{QT}} = \frac{\overline{XA}}{\overline{YT}}. \tag{2}$$

Tương tự

$$\frac{\overline{YF}}{\overline{YH}} = \frac{\overline{YA}}{\overline{XS}}. \tag{3}$$

Từ (2), (3) suy ra

$$\frac{\overline{XE}}{\overline{XH}} \cdot \frac{\overline{YH}}{\overline{YF}} = \frac{\overline{XA} \cdot \overline{XS}}{\overline{YT} \cdot \overline{YA}}. \tag{4}$$

Từ (1), (4) suy ra $\dfrac{\overline{XM} \cdot \overline{XH}}{\overline{YN} \cdot \overline{YH}} = \dfrac{\overline{XE} \cdot \overline{YH}}{\overline{XH} \cdot \overline{YF}}$, hay $\dfrac{\overline{XM}}{\overline{XE}} = \dfrac{\overline{YN}}{\overline{YF}} \cdot \dfrac{YH^2}{XH^2} = \dfrac{\overline{YN}}{\overline{YF}}$. Chú ý rằng $YH = XH$ theo bổ đề 2.1.

Từ đó, cũng theo bổ đề 2.1 và bổ đề 2.2 thì trung điểm $Q$ của $XY$ và các trung điểm của $MN, EF$ thẳng hàng (đpcm).

*Nhận xét.* Khi $AD$ là đường cao của tam giác $ABC$ ta thu được bài toán 1. Bài toán phát biểu với $P$ là điểm bất kỳ sẽ có giá trị ứng dụng lớn trong nhiều trường hợp đặc biệt khác nhau. Sau đây chúng tôi xin dẫn ra một vài ví dụ.

**Bài toán 3.** Cho tam giác $ABC$ và $P$ là điểm bất kỳ. $PA, PB, PC$ lần lượt cắt $BC, CA, AB$ tại $D, E, F$. Gọi $H$ là hình chiếu của $D$ lên $EF$. $HB, HC$ lần lượt cắt các đường tròn ngoại tiếp tam giác $AHE, AHF$ tại $M, N$; $Q$ là hình chiếu của $A$ lên $HD$. Chứng minh rằng đường nối trung điểm của $BC$ và $MN$ đi qua điểm $Q$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (h.3) Gọi $T, S$ lần lượt là giao điểm của $HM, HN$ với $AQ$. Áp dụng bài toán 2 vào trường hợp $P$ bất kỳ của tam giác $AEF$ với $EB, FC$ và $AD$ đồng quy tại $P$ ta thu được điều phải chứng minh. Hoặc có thể chứng minh trực tiếp theo cách khác như sau:

Ta thấy theo tính chất chùm điều hòa thì $HQ$ là phân giác của $\widehat{SHT}$ mà $HQ \perp ST$ suy ra tam giác $HST$ cân tại $H$. Do đó $Q$ là trung điểm $ST$ và $\widehat{HST} = \widehat{HTS}$. Vì $EF \parallel ST$ nên $\widehat{ANS} = 180^\circ - \widehat{ANH} = 180^\circ - \widehat{AFH} = \widehat{BAT}$. Do đó $\triangle SAN \sim \triangle TBA \Rightarrow \dfrac{\overline{SA}}{\overline{TB}} = \dfrac{\overline{SN}}{\overline{TA}}$, suy ra $\overline{SA} \cdot \overline{TA} = \overline{SN} \cdot \overline{TB}$.

Chứng minh tương tự có $\overline{SA} \cdot \overline{TA} = \overline{TM} \cdot \overline{SC}$, suy ra $\overline{TM} \cdot \overline{SC} = \overline{SN} \cdot \overline{TB}$ hay $\dfrac{\overline{SN}}{\overline{SC}} = \dfrac{\overline{TM}}{\overline{TB}}$. Áp dụng bổ đề E.R.I.Q ta có điều phải chứng minh.

*Nhận xét.* Việc áp dụng bài toán 2, bài toán 3 và mô hình giải của bài toán 2, bài toán 3 vào các tam giác khác nhau tạo ra nhiều bài toán mới hoặc bổ đề mới khá thú vị. Ta đến một ví dụ khác áp dụng bài toán 3 như sau:

**Bài toán 4.** Cho tam giác $ABC$ với các đường cao $AD, BE, CF$. $K$ là hình chiếu của $D$ lên $EF$; $KB, KC$ lần lượt cắt các đường tròn ngoại tiếp tam giác $KAE, KAF$ tại $M, N$ khác $K$. Gọi $P, Q$ lần lượt là trung điểm $MN, BC$. Chứng minh rằng $PQ$ và $DK$ cắt nhau trên tiếp tuyến tại $A$ của đường tròn ngoại tiếp tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-06-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** (h.4) Gọi $S, R$ lần lượt là giao điểm $KM, KN$ với tiếp tuyến tại $A$ của đường tròn ngoại tiếp tam giác $ABC$. Chứng minh tương tự bài toán 3 suy ra $DK$ là phân giác $\widehat{BKC}$. Lại có kết quả quen thuộc là $EF \parallel RS$, nên $DK \perp RS$ mà $DK$ lại là phân giác $\widehat{RKS}$ suy ra tam giác $KRS$ cân tại $K$. Gọi $T$ là giao điểm $DK$ và $RS$ thì $T$ là trung điểm $RS$. Đến đây ta thấy ngay mô hình của bài toán số 3 là trung điểm của các đoạn thẳng $MN, BC$ và điểm $T$ thẳng hàng.

Sau đây là một ứng dụng đẹp khác:

**Bài toán 5.** Cho tam giác $ABC$, đường tròn nội tiếp $(I)$ của tam giác tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$; $H$ là hình chiếu của $D$ lên $EF$; $HB, HC$ theo thứ tự cắt các đường tròn ngoại tiếp tam giác $HAE, HAF$ tại $M, N$ khác $H$. Chứng minh rằng trung điểm của $BC, MN$ và $AH$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-06-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** (h.5) Gọi $P, R, Q, T$ lần lượt là trung điểm $BC, EF, AH, MN$. Gọi $S$ là giao điểm $QR$ và $DH$. Dễ dàng chứng minh được $ASHR$ là hình chữ nhật, suy ra $AS$ là phân giác ngoài đỉnh $A$ của tam giác $ABC$ nên $AS \parallel EF$. Gọi $K, L$ lần lượt là giao điểm $AS$ với $HM, HN$. Vẫn sử dụng mô hình bài toán 3 ta suy ra $HS$ là phân giác của $\widehat{KHL}$, mà $DH \perp KL$ suy ra tam giác $HKL$ cân tại $H$. Vậy $S$ là trung điểm $KL$. Áp dụng bài toán 3, ta có $S, T, P$ thẳng hàng và ở trên có $S, T, R, Q$ thẳng hàng. Từ đó suy ra $P, R, Q$ thẳng hàng.

**Bài toán 6.** Cho tam giác $ABC$ với trung tuyến $AM$. Các điểm $E, F$ lần lượt thuộc $CA, AB$ sao cho $EF \parallel BC$. $H$ là hình chiếu của $M$ lên $EF$. $HB, HC$ lần lượt cắt đường tròn ngoại tiếp tam giác $HAE, HAF$ tại $K, L$. Chứng minh rằng $HK = HL$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-06-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** (h.6) Từ $EF \parallel BC$, áp dụng định lý Thales suy ra $\dfrac{\overline{EA}}{\overline{EC}} = \dfrac{\overline{FA}}{\overline{FB}}$, lại có $M$ là trung điểm $BC$ nên $\dfrac{\overline{MB}}{\overline{MC}} = -1$. Áp dụng định lý Ceva cho tam giác $ABC$ với các điểm $M, E, F$ lần lượt thuộc $BC, CA, AB$, ta có $\dfrac{\overline{MB}}{\overline{MC}} \cdot \dfrac{\overline{EC}}{\overline{EA}} \cdot \dfrac{\overline{FA}}{\overline{FB}} = -1$ suy ra $AM, BE, CF$ đồng quy. Chứng minh tương tự bài toán 3 có $HM$ là phân giác $\widehat{KHL}$ và $HM$ đi qua trung điểm $KL$, suy ra tam giác $HKL$ cân tại $H$. Từ đó $HK = HL$ (đpcm).

---

Các bạn hãy làm các bài tập sau áp dụng bài toán 2, 3 và bổ đề E.R.I.Q để luyện tập.

**Bài toán 7.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Đường tròn ngoại tiếp tam giác $BOC$ cắt $AO$ tại $K$ khác $O$. Lấy các điểm $E, F$ lần lượt thuộc $CA, AB$ sao cho $KA$ là phân giác $\widehat{EKF}$. $KE, KF$ lần lượt cắt các đường tròn ngoại tiếp tam giác $KAC, KAB$ tại $M, N$ khác $K$. Chứng minh rằng đường thẳng nối trung điểm của $EF, MN$ đi qua $A$.

**Bài toán 8.** Cho tam giác $ABC$ với $P, Q$ là hai điểm đẳng giác trên phân giác góc $BAC$. $E, F$ là hình chiếu của $P$ lên $CA, AB$. $D$ là hình chiếu của $Q$ lên $BC$. $H$ là hình chiếu của $D$ lên $EF$. $HB, HC$ cắt các đường tròn ngoại tiếp tam giác $HAE, HAF$ tại $M, N$ khác $H$. Chứng minh rằng trung điểm của các đoạn thẳng $BC, MN$ và $AH$ thẳng hàng.

**Bài toán 9.** Cho tam giác $ABC$ với trực tâm $H$. $P$ là điểm bất kỳ trên $AH$. Đường tròn ngoại tiếp các tam giác $APB, APC$ lần lượt cắt $CA, AB$ tại $E, F$. $HB, HC$ lần lượt cắt đường tròn ngoại tiếp tam giác $AHF, AHE$ tại $M, N$ khác $H$. Chứng minh rằng đường thẳng nối điểm Lemoine của hai tam giác $AEF, AMN$ đi qua điểm $A$.
