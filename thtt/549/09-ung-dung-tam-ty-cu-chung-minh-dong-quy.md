---
layout: thtt_article
title: "Ứng dụng tâm tỷ cự vào bài toán chứng minh đồng quy"
slug: "09-ung-dung-tam-ty-cu-chung-minh-dong-quy"
section: "Phương pháp giải toán"
author: "Trần Trung Dũng (CT4, Booyoung, Hà Đông, Hà Nội) – Nguyễn Khánh Lâm (Học viện Cảnh sát nhân dân)"
issue: 549
month: 3
year: 2023
magazine_pages: "35–42"
pages: "35–42"
lang: vi
permalink: /thtt/549/09-ung-dung-tam-ty-cu-chung-minh-dong-quy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Vectơ là một công cụ dùng để chứng minh các bài toán hình học rất hiệu quả. Có nhiều bài toán khi sử dụng vectơ sẽ cho những lời giải hết sức nhanh chóng và đẹp mắt trong khi các lời giải dùng hình học thuần túy lại quá dài dòng và phức tạp. Điển hình trong số đó có thể kể đến các bài toán chứng minh hai đoạn thẳng song song tỉ lệ, chứng minh hai hình có cùng trọng tâm, các bài toán dùng định lý Ceva dạng đại số (xem bài viết *Bàn về một phương pháp sử dụng định lý Ceva* trang 32, TH&TT số 509 tháng 11 năm 2019 của cùng tác giả). Ở bài viết này, tôi muốn đề cập với bạn đọc về một vấn đề khá thú vị và quan trọng của hình học vectơ, đó là về "tâm tỉ cự". Cụ thể hơn là việc ứng dụng lý thuyết tâm tỉ cự vào bài toán chứng minh đồng quy. Xin mời các bạn cùng theo dõi.

### I. Khái quát về tâm tỉ cự

**Bài toán mở đầu.** *Cho tam giác $ABC$ và các số thực $\alpha, \beta, \gamma$ thỏa mãn $\alpha + \beta + \gamma \ne 0$. Chứng minh rằng tồn tại duy nhất một điểm $M$ sao cho $\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \overrightarrow{0}$.*

**Chứng minh.**
- *Sự tồn tại của $M$:* Do $\alpha + \beta + \gamma \ne 0$ nên ít nhất một trong ba tổng sau phải khác không: $\alpha + \beta$, $\beta + \gamma$, $\gamma + \alpha$. Không mất tính tổng quát, giả sử $\beta + \gamma \ne 0$. Trước hết, ta lấy điểm $N$ trên đường thẳng $BC$ sao cho $\beta\overrightarrow{NB} + \gamma\overrightarrow{NC} = \overrightarrow{0}$. Dễ thấy với $\beta + \gamma \ne 0$ thì điểm $N$ như vậy là luôn tồn tại. Sau đó lấy điểm $M$ trên đường thẳng $AN$ sao cho $\alpha\overrightarrow{MA} + (\beta + \gamma)\overrightarrow{MN} = \overrightarrow{0}$, do $\alpha + \beta + \gamma \ne 0$ nên điểm $M$ như vậy cũng luôn tồn tại. Ta chứng minh điểm $M$ thỏa mãn yêu cầu bài toán. Thật vậy, từ $\beta\overrightarrow{NB} + \gamma\overrightarrow{NC} = \overrightarrow{0}$ ta có:
  $$\beta(\overrightarrow{NM} + \overrightarrow{MB}) + \gamma(\overrightarrow{NM} + \overrightarrow{MC}) = \overrightarrow{0} \Leftrightarrow \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = (\beta + \gamma)\overrightarrow{MN}.$$
  Thay vào đẳng thức $\alpha\overrightarrow{MA} + (\beta + \gamma)\overrightarrow{MN} = \overrightarrow{0}$ ta thu được điều phải chứng minh.
- *Sự duy nhất của $M$:* Giả sử có điểm $M'$ cũng thỏa mãn $\alpha\overrightarrow{M'A} + \beta\overrightarrow{M'B} + \gamma\overrightarrow{M'C} = \overrightarrow{0}$. Bằng cách chèn điểm $M$ vào đẳng thức vectơ này ta suy ra:
  $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = (\alpha + \beta + \gamma)\overrightarrow{MM'} \Rightarrow (\alpha + \beta + \gamma)\overrightarrow{MM'} = \overrightarrow{0} \Rightarrow \overrightarrow{MM'} = \overrightarrow{0}.$$
  Tức là $M \equiv M'$. Do đó $M$ là điểm duy nhất thỏa mãn.

Nếu $\alpha + \beta + \gamma = 0$: nếu $\alpha = \beta = \gamma = 0$ thì mọi điểm $M$ đều thỏa mãn (vô số điểm); nếu tồn tại một tổng khác không (ví dụ $\beta + \gamma \ne 0$) thì suy ra $\overrightarrow{MA} = \overrightarrow{MN}$, vô lý (không tồn tại điểm $M$).

**Định lý.** *Trong mặt phẳng, xét $n$ điểm phân biệt $A_1, A_2, \dots, A_n$ và $n$ số thực $\alpha_1, \alpha_2, \dots, \alpha_n$ thỏa mãn $\alpha_1 + \alpha_2 + \dots + \alpha_n \ne 0$. Khi đó tồn tại duy nhất một điểm $M$ thỏa mãn $\sum_{i=1}^n \alpha_i \overrightarrow{MA_i} = \overrightarrow{0}$.*

Điểm $M$ được gọi là **"tâm tỉ cự"** của hệ điểm $\{A_1, A_2, \dots, A_n\}$ với các hệ số tương ứng $\{\alpha_1, \alpha_2, \dots, \alpha_n\}$.

**Chứng minh.** Ta chứng minh bằng quy nạp. Với $n = 2$ hiển nhiên; $n = 3$ đã chứng minh ở trên. Giả sử định lý đúng tới $n = k$ ($k \ge 3$). Xét $k + 1$ điểm $A_1, \dots, A_{k+1}$ và $k + 1$ số thực $\alpha_1, \dots, \alpha_{k+1}$ có tổng khác $0$. Khi đó tồn tại ít nhất một trong các tổng $\sum_{i=1}^{k+1}\alpha_i - \alpha_j$ ($j = \overline{1, k+1}$) khác $0$. Không mất tính tổng quát, giả sử $\alpha_2 + \dots + \alpha_{k+1} \ne 0$. Theo giả thiết quy nạp tồn tại $N$ sao cho $\sum_{i=2}^{k+1} \alpha_i \overrightarrow{NA_i} = \overrightarrow{0}$. Lấy $M$ trên $A_1 N$ sao cho $\alpha_1\overrightarrow{MA_1} + \left(\sum_{i=2}^{k+1}\alpha_i\right)\overrightarrow{MN} = \overrightarrow{0}$. Chèn điểm $M$ vào $\sum_{i=2}^{k+1}\alpha_i\overrightarrow{NA_i} = \overrightarrow{0}$ ta thu được $\left(\sum_{i=2}^{k+1}\alpha_i\right)\overrightarrow{MN} = \sum_{i=2}^{k+1}\alpha_i\overrightarrow{MA_i}$, do đó $\sum_{i=1}^{k+1}\alpha_i\overrightarrow{MA_i} = \overrightarrow{0}$ (đpcm). Sự duy nhất chứng minh tương tự.

**Một số tính chất:**
1) Khi $\alpha_1 = \alpha_2 = \dots = \alpha_n$ thì $M$ gọi là *trọng tâm* của hệ điểm $\{A_1, A_2, \dots, A_n\}$.
2) *Công thức thu gọn:* Với mọi điểm $O$, ta có $\sum_{i=1}^n \alpha_i \overrightarrow{OA_i} = \left(\sum_{i=1}^n \alpha_i\right)\overrightarrow{OM}$.

### II. Ứng dụng tâm tỉ cự vào bài toán chứng minh đồng quy

**Bài toán.** *Cho tam giác $ABC$ có trọng tâm $G$ và một điểm $M$ bất kỳ. Gọi $D$, $E$, $F$ theo thứ tự là các điểm đối xứng với $M$ qua trung điểm của các đoạn $BC$, $CA$, $AB$. Chứng minh rằng $AD$, $BE$, $CF$ đồng quy tại một điểm nằm trên $MG$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-09-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài toán mở đầu phần II: Tam giác ABC, trọng tâm G, điểm M và các điểm đối xứng D, E, F">
</figure>

**Lời giải.** Gọi $T$ là tâm tỉ cự của hệ điểm $\{A, B, C, M\}$ với các hệ số tương ứng $\{1, 1, 1, -1\}$. Như vậy ta có:
$$\overrightarrow{TA} + \overrightarrow{TB} + \overrightarrow{TC} - \overrightarrow{TM} = \overrightarrow{0} \quad (1).$$
Gọi $X$, $Y$, $Z$ lần lượt là trung điểm của các cạnh $BC$, $CA$, $AB$. Dễ thấy $\overrightarrow{TB} + \overrightarrow{TC} = 2\overrightarrow{TX} = \overrightarrow{TM} + \overrightarrow{TD}$ (tính chất đường trung tuyến). Kết hợp với (1) suy ra:
$$\overrightarrow{TA} + (\overrightarrow{TM} + \overrightarrow{TD}) - \overrightarrow{TM} = \overrightarrow{0} \Rightarrow \overrightarrow{TA} + \overrightarrow{TD} = \overrightarrow{0}.$$
Điều này có nghĩa là $T$ là trung điểm của $AD$. Chứng minh hoàn toàn tương tự ta suy ra $T$ là trung điểm của $BE$ và $CF$. Như vậy rõ ràng $AD$, $BE$, $CF$ đồng quy.

Bây giờ ta chứng minh $T$ nằm trên $MG$. Do $G$ là trọng tâm tam giác $ABC$ nên $\overrightarrow{TA} + \overrightarrow{TB} + \overrightarrow{TC} = 3\overrightarrow{TG}$. Kết hợp với (1) ta được $3\overrightarrow{TG} - \overrightarrow{TM} = \overrightarrow{0}$, điều này nói lên rằng $T$, $G$, $M$ thẳng hàng, tức là $T$ nằm trên $MG$. Vậy bài toán được chứng minh hoàn toàn.

**Phương pháp chung chứng minh đồng quy bằng tâm tỉ cự:**
- **Bước 1:** Gọi $T$ là tâm tỉ cự của một hệ điểm cố định với các hệ số cụ thể thích hợp (điểm này chính là điểm đồng quy).
- **Bước 2:** Từ đẳng thức vectơ thu được ở bước 1, biến đổi để chứng minh $T$ thuộc một trong ba đường thẳng cần chứng minh đồng quy (tạo đẳng thức dạng $\overrightarrow{TA} = k\overrightarrow{TD}$).
- **Bước 3:** Tương tự suy ra $T$ thuộc hai đường thẳng còn lại và kết luận tính đồng quy.

**Bổ đề.** *Cho $A$, $B$, $C$ là ba điểm thẳng hàng. Khi đó với một điểm $M$ bất kỳ ta luôn có đẳng thức vectơ:*
$$\overrightarrow{MB} = \frac{\overline{CB} }{\overline{CA} }\overrightarrow{MA} + \frac{\overline{AB} }{\overline{AC} }\overrightarrow{MC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-09-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề vectơ với ba điểm thẳng hàng A, B, C">
</figure>

*Chú ý:* Kết quả trên không phụ thuộc vào thứ tự của ba điểm $A$, $B$, $C$ trên đường thẳng đi qua chúng.

**Bài 1.** *Cho đường tròn $(O)$ và các đường tròn $(O_1)$, $(O_2)$, $(O_3)$ cùng tiếp xúc trong với $(O)$ và đôi một tiếp xúc ngoài với nhau. Các điểm $A_1$, $A_2$, $A_3$ theo thứ tự là tiếp điểm của $(O)$ với $(O_1)$, $(O_2)$, $(O_3)$. Các điểm $B_1$, $B_2$, $B_3$ theo thứ tự là tiếp điểm của các cặp đường tròn $(O_2), (O_3)$; $(O_3), (O_1)$; $(O_1), (O_2)$. Chứng minh rằng $A_1B_1$, $A_2B_2$, $A_3B_3$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-09-3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 1: Đường tròn (O) và ba đường tròn (O1), (O2), (O3) tiếp xúc trong với (O) và đôi một tiếp xúc ngoài">
</figure>

**Phân tích.** Hệ điểm cố định ở đây là $\{O, O_1, O_2, O_3\}$ với các hệ số $\{x, y, z, t\}$. Do $O, O_1, A_1$ thẳng hàng nên muốn tạo ra $\overrightarrow{TA_1}$ từ $x\overrightarrow{TO} + y\overrightarrow{TO_1}$ thì $x : y = \dfrac{\overline{A_1O_1} }{\overline{OA_1} } = -\dfrac{R_1}{R} = -\dfrac{1}{R} : \dfrac{1}{R_1}$ (1). Tương tự, do $O_2, O_3, B_1$ thẳng hàng nên $z : t = -\dfrac{\overline{O_3B_1} }{\overline{O_2B_1} } = \dfrac{R_3}{R_2} = \dfrac{1}{R_2} : \dfrac{1}{R_3}$ (2). Từ (1) và (2) ta chọn bộ hệ số đối xứng $\left\{-\dfrac{1}{R}; \dfrac{1}{R_1}; \dfrac{1}{R_2}; \dfrac{1}{R_3}\right\}$.

**Lời giải.** Gọi $R, R_1, R_2, R_3$ lần lượt là bán kính của các đường tròn $(O), (O_1), (O_2), (O_3)$. Gọi $T$ là tâm tỉ cự của hệ điểm $\{O, O_1, O_2, O_3\}$ với các hệ số tương ứng $\left\{-\dfrac{1}{R}; \dfrac{1}{R_1}; \dfrac{1}{R_2}; \dfrac{1}{R_3}\right\}$. Như thế ta có:
$$-\frac{1}{R}\overrightarrow{TO} + \frac{1}{R_1}\overrightarrow{TO_1} + \frac{1}{R_2}\overrightarrow{TO_2} + \frac{1}{R_3}\overrightarrow{TO_3} = \overrightarrow{0}.$$
Do $O, O_1, A_1$ thẳng hàng nên ta có $\overrightarrow{TO_1} = \dfrac{\overline{A_1O_1} }{\overline{A_1O} }\overrightarrow{TO} + \dfrac{\overline{OO_1} }{\overline{OA_1} }\overrightarrow{TA_1}$, suy ra:
$$\overrightarrow{TA_1} = \frac{\overline{OA_1} }{\overline{OO_1} }\left(\overrightarrow{TO_1} + \frac{\overline{A_1O_1} }{\overline{OA_1} }\overrightarrow{TO}\right) = \frac{\overline{OA_1} }{\overline{OO_1} }\left(\overrightarrow{TO_1} - \frac{R_1}{R}\overrightarrow{TO}\right) = \frac{\overline{OA_1} \cdot R_1}{\overline{OO_1} }\left(\frac{1}{R_1}\overrightarrow{TO_1} - \frac{1}{R}\overrightarrow{TO}\right).$$
Do $O_2, O_3, B_1$ thẳng hàng nên ta cũng có:
$$\overrightarrow{TB_1} = \frac{\overline{O_2B_1} }{\overline{O_2O_3} }\overrightarrow{TO_3} + \frac{\overline{O_3B_1} }{\overline{O_3O_2} }\overrightarrow{TO_2} = \frac{\overline{O_2B_1} }{\overline{O_2O_3} }\left(\overrightarrow{TO_3} + \frac{R_3}{R_2}\overrightarrow{TO_2}\right) = \frac{\overline{O_2B_1} \cdot R_3}{\overline{O_2O_3} }\left(\frac{1}{R_3}\overrightarrow{TO_3} + \frac{1}{R_2}\overrightarrow{TO_2}\right).$$
Chú ý rằng $-\left(-\dfrac{1}{R}\overrightarrow{TO} + \dfrac{1}{R_1}\overrightarrow{TO_1}\right) = \dfrac{1}{R_2}\overrightarrow{TO_2} + \dfrac{1}{R_3}\overrightarrow{TO_3}$ nên ta suy ra:
$$\frac{\overline{O_2O_3} }{\overline{O_2B_1} \cdot R_3}\overrightarrow{TB_1} = -\frac{\overline{OO_1} }{\overline{OA_1} \cdot R_1}\overrightarrow{TA_1}.$$
Điều này chứng tỏ $T$ nằm trên $A_1B_1$. Hoàn toàn tương tự, ta chứng minh được $T$ cũng nằm trên $A_2B_2$ và $A_3B_3$. Vậy $A_1B_1$, $A_2B_2$, $A_3B_3$ đồng quy.

**Bài 2.** *Cho tam giác $ABC$ và các đường tròn $(O_1)$, $(O_2)$, $(O_3)$ nằm trong tam giác, đôi một tiếp xúc ngoài với nhau và theo thứ tự tiếp xúc với hai cạnh của các góc $BAC$, $CBA$, $ACB$. Gọi $D$, $E$, $F$ theo thứ tự là tiếp điểm của các cặp đường tròn $(O_2), (O_3)$; $(O_3), (O_1)$; $(O_1), (O_2)$. Chứng minh rằng $AD$, $BE$, $CF$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-09-4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 2: Ba đường tròn Malfatti (O1), (O2), (O3) trong tam giác ABC">
</figure>

**Phân tích.** Để chứng minh $T \in AD$, ta cần biểu diễn $\overrightarrow{TA}$ và $\overrightarrow{TD}$ qua các cặp điểm thẳng hàng với $A$ và $D$. Với $D$ ta có $O_2, O_3, D$ thẳng hàng. Với $A$, vì $AO_1$ là tia phân giác góc $\widehat{BAC}$ nên gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$ thì $A, O_1, I$ thẳng hàng (và tương tự $B, O_2, I$; $C, O_3, I$). Vậy hệ điểm cố định là $\{I, O_1, O_2, O_3\}$. Hạ $O_1H, IK \perp AC$, theo định lý Thales có $\dfrac{\overline{AO_1} }{\overline{IA} } = -\dfrac{r_1}{r} = -\dfrac{1}{r} : \dfrac{1}{r_1}$, và $z : t = \dfrac{r_3}{r_2} = \dfrac{1}{r_2} : \dfrac{1}{r_3}$.

**Lời giải.** Gọi $r, r_1, r_2, r_3$ lần lượt là bán kính các đường tròn $(I)$ nội tiếp tam giác $ABC$, $(O_1)$, $(O_2)$, $(O_3)$. Gọi $T$ là tâm tỉ cự của hệ điểm $\{I, O_1, O_2, O_3\}$ với các hệ số tương ứng $\left\{-\dfrac{1}{r}; \dfrac{1}{r_1}; \dfrac{1}{r_2}; \dfrac{1}{r_3}\right\}$. Như thế ta có:
$$-\frac{1}{r}\overrightarrow{TI} + \frac{1}{r_1}\overrightarrow{TO_1} + \frac{1}{r_2}\overrightarrow{TO_2} + \frac{1}{r_3}\overrightarrow{TO_3} = \overrightarrow{0}.$$
Do $A, O_1, I$ thẳng hàng nên ta có $\overrightarrow{TO_1} = \dfrac{\overline{IO_1} }{\overline{IA} }\overrightarrow{TA} + \dfrac{\overline{AO_1} }{\overline{AI} }\overrightarrow{TI}$, suy ra:
$$\overrightarrow{TA} = \frac{\overline{IA} }{\overline{IO_1} }\left(\overrightarrow{TO_1} + \frac{\overline{AO_1} }{\overline{IA} }\overrightarrow{TI}\right) = \frac{\overline{IA} }{\overline{IO_1} }\left(\overrightarrow{TO_1} - \frac{r_1}{r}\overrightarrow{TI}\right) = \frac{\overline{IA} \cdot r_1}{\overline{IO_1} }\left(\frac{1}{r_1}\overrightarrow{TO_1} - \frac{1}{r}\overrightarrow{TI}\right).$$
Do $D, O_2, O_3$ thẳng hàng nên ta có:
$$\overrightarrow{TD} = \frac{\overline{O_2D} }{\overline{O_2O_3} }\overrightarrow{TO_3} + \frac{\overline{O_3D} }{\overline{O_3O_2} }\overrightarrow{TO_2} = \frac{\overline{O_2D} \cdot r_3}{\overline{O_2O_3} }\left(\frac{1}{r_3}\overrightarrow{TO_3} + \frac{1}{r_2}\overrightarrow{TO_2}\right).$$
Chú ý rằng $-\left(\dfrac{1}{r_1}\overrightarrow{TO_1} - \dfrac{1}{r}\overrightarrow{TI}\right) = \dfrac{1}{r_3}\overrightarrow{TO_3} + \dfrac{1}{r_2}\overrightarrow{TO_2}$ nên ta suy ra:
$$\frac{\overline{O_2O_3} }{\overline{O_2D} \cdot r_3}\overrightarrow{TD} = -\frac{\overline{IO_1} }{\overline{IA} \cdot r_1}\overrightarrow{TA}.$$
Điều này chứng tỏ $T$ nằm trên $AD$. Hoàn toàn tương tự, ta chứng minh được $T$ cũng nằm trên $BE$ và $CF$. Vậy $AD$, $BE$, $CF$ đồng quy.

### III. Bài tập áp dụng

**Bài 1.** Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. $AM$, $BM$, $CM$ theo thứ tự cắt $BC$, $CA$, $AB$ tại $D$, $E$, $F$. Gọi $I$, $J$, $K$ lần lượt là các điểm đối xứng với $M$ qua trung điểm của $EF$, $FD$, $DE$. Chứng minh rằng $AI$, $BJ$, $CK$ đồng quy.

**Bài 2.** Cho tam giác $ABC$ có các điểm $M$, $N$, $P$ lần lượt thuộc các cạnh $BC$, $CA$, $AB$ sao cho $MC = 2MB$, $NC = 3NA$, $PA = 2PB$. Gọi $D$, $E$ lần lượt là trung điểm của $NP$, $PM$; $F$ là điểm trên đoạn thẳng $MN$ sao cho $FN = 3FM$. Chứng minh rằng $AD$, $BE$, $CF$ đồng quy.
