---
layout: thtt_article
title: "Phép quay và một ứng dụng của nó"
slug: "06-phep-quay-va-mot-ung-dung-cua-no"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Bùi Hưng (Lớp 2C Toán, Đại học Sư phạm 2 Hà Nội)"
issue: 105
month: "11–12"
year: 1978
magazine_pages: "13–15"
lang: vi
permalink: /thtt/105/06-phep-quay-va-mot-ung-dung-cua-no/
---

Trong bài «Sử dụng định lý hàm số côsin để giải một dạng bài toán» đăng trong số báo 98, tác giả đã vận dụng định lý hàm số côsin bước đầu giải quyết khá thành công một số bài toán loại: Xác định hình dạng của một tam giác mà đỉnh là ba đỉnh mới của ba tam giác có dạng xác định dựng thêm ở ngoài một tam giác đã cho. Là một độc giả yêu toán, tôi đã cố gắng giải quyết câu hỏi tác giả đã đặt ra: Phải chăng sử dụng định lý hàm số côsin là phương pháp chung để giải bài toán cùng dạng? Trong khi giải các bài toán có dạng đã nêu, ngoài việc sử dụng phương pháp ở trên tôi tìm một hướng đi mới: *Sử dụng phép quay*, đó là ý nghĩ của tôi trong thời gian qua. Với phương pháp này, bài toán nêu ở trên vẫn chưa được giải quyết trọn vẹn, song nó cho phép ta — với cái nhìn và ý nghĩ đúng đắn táo bạo — giải được một số bài toán khá ngắn gọn. Bây giờ tôi sẽ trình bày cùng các bạn.

Nếu bước đầu làm quen với phép quay thì bạn chỉ cần nhớ rằng khi quay một hình $M$ quanh điểm $O$ một góc $\alpha$ nào đó thì hình dạng và độ lớn của $M$ được bảo toàn, còn một đường thẳng $a$ của hình $M$ sau phép quay biến thành $a'$, thì góc giữa $a$ và $a'$ là $\alpha$. Ta sử dụng phép quay để giải quyết một số bài toán có dạng đã nêu.

**Bài toán 1.** Dựng về phía ngoài tam giác $ABC$ hai tam giác vuông cân $ABC_1$ và $ACB_1$ (vuông tại $C_1$ và $B_1$). $I$ là trung điểm của đoạn $BC$. Chứng minh $\widehat{C_1IB_1}$ là góc vuông.

*Giải.* Lấy $BC$ làm cạnh huyền ta dựng tam giác vuông cân $BCA_1$ về phía ngoài tam giác $ABC$. Quay tam giác $CB_1I$ quanh $C$ góc $45^\circ$ thì $B_1 \to B'_1,\; I \to I_1$. Ta có:

$$\frac{CB'_1}{CA} = \frac{CB_1}{CA} = \frac{\sqrt{2}}{2}; \qquad \frac{CI_1}{CA_1} = \frac{CI}{CA_1} = \frac{\sqrt{2}}{2}.$$

Vậy

$$\frac{CB'_1}{CA} = \frac{CI_1}{CA_1} = \frac{\sqrt{2}}{2}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-06-b1.svg' | relative_url }}" alt="Hình minh họa Bài toán 1: Dùng phép quay chứng minh tam giác IB1C1 vuông cân">
  <figcaption>Hình minh họa Bài toán 1</figcaption>
</figure>

Tương tự khi quay tam giác $BC_1I$ đi một góc $-45^\circ$ quanh $B$ thì $C_1 \to C'_1,\; I \to I_2$, ta cũng sẽ có:

$$\frac{BC'_1}{BA} = \frac{BI_2}{BA_1} = \frac{\sqrt{2}}{2}. \tag{2}$$

Kết hợp (1) và (2) ta có $C'_1I_2 \parallel B'_1I_1$ (cùng song song với $AA_1$).

Do đó $IC_1$ và $IB_1$ vuông góc với nhau, tức là $\widehat{C_1IB_1}$ bằng $1$ vuông.

Mặt khác ta cũng thấy $C'_1I_2 = B'_1I_1 \Rightarrow IC_1 = IB_1$. Do đó $IB_1C_1$ là tam giác vuông cân đỉnh là $I$.

Rõ ràng cách giải này khá gọn song cần tinh ý trong việc dựng thêm tam giác $BCA_1$ và việc chọn góc quay.

**Bài toán 2.** Cho hình bình hành $ABCD$, trên các cạnh về phía ngoài của nó ta dựng các hình vuông. Chứng minh tâm của bốn hình vuông này lại là một hình vuông có tâm là giao điểm của hai đường chéo hình bình hành.

*Giải.* Có thể nói đây là hệ quả suy ra từ bài toán 1, mời các bạn theo dõi cách giải sau đây. Xét tam giác $ABD$, $I$ là trung điểm của $BD$, $\triangle AA_1D$ và $\triangle ABB_1$ là hai tam giác vuông cân. Theo bài toán 1, ta có $A_1IB_1$ là tam giác vuông cân. Tương tự cho các tam giác $B_1IC_1,\; C_1ID_1$ và $D_1IA_1$. Tổng hợp lại ta có $A_1B_1C_1D_1$ là hình vuông tâm là $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-06-b2.svg' | relative_url }}" alt="Hình minh họa Bài toán 2: Tâm bốn hình vuông dựng trên các cạnh hình bình hành tạo thành hình vuông">
  <figcaption>Hình minh họa Bài toán 2</figcaption>
</figure>

Chú ý $A_1, B_1, C_1, D_1$ là tâm của bốn hình vuông vừa dựng theo đầu bài.

Với hướng đi đã chọn ta giải tiếp một số bài toán cùng dạng và khó hơn. Để dễ thấy sự ưu việt của phương pháp này ta lấy lại các thí dụ quen thuộc.

**Bài toán 3** *(đề thi vòng 1 chọn vào đội tuyển toán quốc tế 1974).* Cho tam giác $ABC$, dựng ra ngoài trên hai cạnh của tam giác đó hai tam giác vuông $ABD$ và $BCE$ sao cho $\widehat{DAB} = \widehat{EBC} = 30^\circ,\; \widehat{D} = \widehat{E} = 90^\circ$. Lấy $F$ trên $AC$ sao cho $CF = FA/3$. Tìm ba góc của tam giác $DEF$.

*Giải.* Ta thấy rằng bài toán 3 rất giống bài toán 1 chỉ khác đôi chút như sau:

- Các tam giác dựng thêm là tam giác vuông có các góc nhọn là $30^\circ$ và $60^\circ$.
- Điểm $F$ chia $AC$ theo tỉ số $3 : 1$.

Sự khác nhau ấy gợi cho ta thấy rằng việc dựng thêm tam giác phụ phải có những điểm khác trước. Phải chăng cần dựng thêm tam giác đồng dạng với những tam giác đã dựng theo bài ra?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-06-b3.svg' | relative_url }}" alt="Hình minh họa Bài toán 3: Tìm ba góc tam giác DEF bằng hai phép quay">
  <figcaption>Hình minh họa Bài toán 3</figcaption>
</figure>

Ta dựng thêm về phía ngoài tam giác $ABC$ một tam giác vuông $AIC$ sao cho $\widehat{AIC} = 90^\circ,\; \widehat{ACI} = 60^\circ$. Khi ấy đoạn $IF$ chia $AIC$ thành hai tam giác đồng dạng với các tam giác vuông $ABD, BCE$ và $AIC$. Thực hiện hai phép quay:

1. Quay tam giác $ADF$ đi góc $-30^\circ$ quanh $A$: $D \to D_1,\; F \to F_1$, ta có

$$\frac{AD_1}{AB} = \frac{AF_1}{AI} = \frac{\sqrt{3}}{2} \implies D_1F_1 \parallel BI \quad \text{và} \quad \frac{D_1F_1}{BI} = \frac{\sqrt{3}}{2}.$$

2. Quay tam giác $CEF$ đi góc $60^\circ$ quanh $C$: $E \to E_1,\; F \to F_2$, ta cũng suy ra được

$$E_1F_2 \parallel BI \quad \text{và} \quad \frac{E_1F_2}{BI} = \frac{1}{2}.$$

Chú ý rằng $D_1F_1$ là ảnh của $DF$ qua phép quay thứ nhất, $E_1F_2$ là ảnh của $EF$ qua phép quay thứ hai, suy ra $DF \perp FE$.

Mặt khác $EF/DF = E_1F_2/D_1F_1 = 1/\sqrt{3}$. Do đó $\widehat{EDF} = 30^\circ$ còn $\widehat{DFE} = 60^\circ$ (và $\widehat{DEF} = 90^\circ$ — chú ý theo kết quả $DF \perp FE$ thì $\widehat{DFE} = 90^\circ,\; \widehat{EDF} = 30^\circ,\; \widehat{DEF} = 60^\circ$).

Đối với bài toán thi quốc tế lần 17 ta cũng giải khá dễ dàng.

**Bài toán 4.** Cho tam giác $ABC$. Dựng về phía ngoài tam giác ấy các tam giác $BCP,\; AQC$ và $ABR$ sao cho:

$$\widehat{PBC} = \widehat{QAC} = 45^\circ, \qquad \widehat{BCP} = \widehat{ACQ} = 30^\circ, \qquad \widehat{ABR} = \widehat{BAR} = 15^\circ.$$

Chứng minh tam giác $QRP$ vuông cân.

*Giải.* Bài toán này có nhiều cách giải, mỗi cách có một cái hay riêng của nó. Sau đây tôi xin trình bày một cách giải không đòi hỏi kiến thức cao hơn lớp 8 phổ thông.

Dựng ra phía ngoài $ABC$ một tam giác đều $ABC_1$ (xem hình).

Rõ ràng $\triangle BPC \sim \triangle AQC \sim \triangle ARC_1 \sim \triangle BRC_1$.

Quay $\triangle BPR$ quanh $B$ một góc $45^\circ$ thì $P \to P_1,\; R \to R_1$ và có

$$\frac{BP_1}{BC} = \frac{BR_1}{BC_1} = \frac{BP}{BC}. \tag{1}$$

Tương tự, quay $\triangle AQR$ quanh $A$ đi một góc $-45^\circ$ thì $Q \to Q_1,\; R \to R_2$ cũng sẽ có:

$$\frac{AQ_1}{AC} = \frac{AR_2}{AC_1} = \frac{AQ}{AC}. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-06-b4.svg' | relative_url }}" alt="Hình minh họa Bài toán 4: Chứng minh tam giác QRP vuông cân bằng phép quay">
  <figcaption>Hình minh họa Bài toán 4</figcaption>
</figure>

So sánh (1) và (2) chú ý thêm rằng $BP/BC = AQ/AC$ do $\triangle AQC \sim \triangle BPC$, từ đó rút ra

$$P_1R_1 \parallel Q_1R_2 \quad \text{và} \quad P_1R_1 = Q_1R_2.$$

Suy ra $QR \perp RP$ và $QR = RP$. Tam giác $QRP$ là tam giác vuông cân.

Nói chung các bài toán nêu ra đã được giải quyết trọn vẹn song ta không dừng ở đây. Nếu để ý đến những điểm giống nhau và khác nhau của các bài toán trên ta thấy rằng: Những tam giác dựng thêm theo đầu bài có dạng khá đặc biệt. Phải chăng chúng chỉ là những trường hợp riêng của bài toán tổng quát nào đấy? Bài toán 1 và 3 có những nét khá giống nhau được giải hoàn toàn như nhau. Nếu quan niệm góc suy biến thành đoạn thẳng là góc nhọn $0^\circ$ thì ta thấy rằng cả ba bài toán 1, 3 và 4 đều rất giống nhau: Các tam giác dựng thêm có ba loại góc nhọn — được sắp đặt không phải là tùy tiện — mà tổng của chúng là $90^\circ$. Phải chăng đây là điều kiện phải có, đây là đầu mối của vấn đề chăng? Từ những phát hiện nhỏ ấy cộng với tính tò mò của mình, tôi đã đề ra bài toán 10/97 và lời giải của nó đã được đăng trên số báo 100.

Từ kết quả của bài toán đó ta soi lại các bài toán 1, 3, 4 thì thấy những nhận xét và kết quả đã thu được là đúng.

Tìm và giải bài toán tổng quát của dạng bài toán trên là một ý nghĩ đang dằn vặt và thôi thúc tôi trong thời gian qua.

Các bạn thân mến! Qua bài báo tôi muốn giới thiệu cùng các bạn một phương pháp giải toán; đồng thời vạch ra một thắc mắc, một điều chưa được giải quyết để các bạn suy nghĩ thêm. Hẹn gặp lại các bạn.
